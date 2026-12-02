"""Check OpenAPI examples and internal links in the built site."""
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from jsonschema import Draft202012Validator, FormatChecker


def verify_api():
    spec_path = Path("docs/api/openapi.json")
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    operation = spec["paths"]["/v1/incidents/{incident_id}"]["get"]
    checks = 0

    def check(node):
        nonlocal checks
        schema = node["schema"]
        if "$ref" in schema:
            _, *parts = schema["$ref"].split("/")
            schema = spec
            for part in parts:
                schema = schema[part]
        Draft202012Validator(schema, format_checker=FormatChecker()).validate(node["example"])
        checks += 1

    for parameter in operation["parameters"]:
        check(parameter)
    for response in operation["responses"].values():
        for example in response["content"].values():
            check(example)
        for header in response.get("headers", {}).values():
            check(header)
    page = spec_path.with_name("index.md").read_text(encoding="utf-8")
    match = re.search(r"```json\n(.+?)\n```", page, re.S)
    assert match
    assert json.loads(match.group(1)) == operation["responses"]["200"]["content"]["application/json"]["example"]
    print(f"Validated {checks} API examples, including the page's response example.")


class HtmlPage(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        for attr in ("href", "src"):
            if attr in attrs:
                self.links.append(attrs[attr])


def verify_site():
    pages = {p.resolve(): HtmlPage(p) for p in Path("site").rglob("*.html")}
    assert len(pages) >= 6
    for page, content in pages.items():
        for link in content.links:
            parsed = urlsplit(link)
            if parsed.netloc or parsed.scheme:
                continue
            assert not parsed.path.startswith("/"), f"Not project-relative: {page.name} {link}"
            path = (page.parent / unquote(parsed.path)).resolve() if parsed.path else page
            if path.is_dir():
                path = path / "index.html"
            assert path.is_file(), f"Missing file: {page.name} {link}"
            if parsed.fragment and path in pages:
                assert unquote(parsed.fragment) in pages[path].ids, f"Missing anchor: {page.name} {link}"
    print(f"Validated links, assets, and anchors across {len(pages)} HTML pages.")


if __name__ == "__main__":
    verify_api()
    verify_site()
