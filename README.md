# Software & SaaS Editing Portfolio

A standalone MkDocs site. Three case studies, their supporting artifacts, and an About page are in `docs/`.

## Preview locally

From this directory, with Python 3.10 or newer:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
openapi-spec-validator docs/api/openapi.json
mkdocs build --strict
python scripts/verify.py
mkdocs serve
```

On PowerShell, activate with `.venv\Scripts\Activate.ps1`. Open the local address printed by MkDocs. For a no-install preview, extract the separate preview ZIP and open its `index.html` in a desktop browser.

## Review prose

With [Vale](https://vale.sh/docs/install) installed:

```sh
vale sync
vale docs/api/index.md docs/saas/index.md
```

Review suggestions in context. The pages intentionally include unedited “Before” text, so a Vale warning is not automatically a defect. Vale suggestions are advisory, not a deployment gate.

## Publish on GitHub Pages

1. Review the site and optional attribution. Create a public GitHub repository under the account you want readers to see. Use an empty repository if you plan to push the commands below.
2. Select **Settings > Pages** and under **Build and deployment > Source**, select **GitHub Actions**.
3. Push the source, including the hidden `.github` directory. If you already have a repository, copy the source into it and use its existing Git setup. For a new empty repository:

   ```sh
   git init -b main
   git add .
   git commit -m "Build technical editing portfolio"
   git remote add origin YOUR_GITHUB_REPOSITORY_URL
   git push -u origin main
   ```

4. In **Actions**, check the result of **Build and deploy portfolio**. If you enabled Pages after the initial push, run the workflow manually on `main`. Open the deployment URL and verify the three case studies.

See [GitHub's Pages workflow guide](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).

## OpenDesign contribution

The Docker quickstart patch was submitted as [OpenDesign PR #9756](https://github.com/nexu-io/open-design/pull/9756). It is not merged. The portfolio includes the source excerpt, the proposed edit, and a downloadable patch.
