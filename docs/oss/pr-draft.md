# Draft pull request: Check Docker Engine availability in the quickstart

**Target:** `nexu-io/open-design:main`  
**File:** `QUICKSTART.md`  
**Status:** This is the original preparation draft. [OpenDesign PR #9756](https://github.com/nexu-io/open-design/pull/9756) is the submitted version.

## Why

The Docker quickstart verifies the Compose version, but that check can pass even when Docker Desktop isn’t running. Readers then discover the connection error at `docker compose up -d`, after setting up the environment file.

## What changed

- List a running Docker Desktop instance as a prerequisite.
- Check the engine connection with `docker info` before setup.
- Explain what to do if the CLI cannot connect and link to Docker’s troubleshooting guide.

This is a docs-only follow-up to nexu-io/open-design#2801. #2807 covered discovery of the source-install daemon URL; this patch covers the Docker quickstart prerequisite. It does not change CLI behavior.

## Validation

- [x] Confirmed `docker compose version` and `docker info` behavior in Docker’s CLI and daemon troubleshooting docs.
- [x] Ran `git diff --check` and `git apply --check` against the pinned upstream file.
- [ ] Suggested manual review: with Docker Desktop stopped, check that Compose still reports a version while `docker info` cannot connect. Start Docker Desktop, then rerun `docker info` in the same terminal and confirm it returns server information.

## Original submission checklist

Search the current pull requests for the same quickstart edit and review the project’s latest [contribution guidance](https://github.com/nexu-io/open-design/blob/main/CONTRIBUTING.md). Rebase to current `main` and recheck the patch and preview. Add a GitHub PR link to the portfolio only if one is actually submitted.

```bash
git switch -c docs/docker-quickstart-preflight
git apply --check /path/to/open-design-docker-preflight.patch
git apply /path/to/open-design-docker-preflight.patch
git diff --check
git add QUICKSTART.md
git commit -m "docs: check Docker Engine before quickstart"
```
