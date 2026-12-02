# About this site

This portfolio uses Markdown and MkDocs. Each case study includes a before and after, explains the changes, and states what was checked. The open-source sample is a proposed contribution. The API and help-center samples are independent exercises.

## Editorial workflow

Start with the reader’s task. Check setup steps against project sources, API language against the contract, and UI instructions against current help. Keep technical corrections separate from wording changes so an engineer or product reviewer can verify them quickly.

## Build and review

The site uses a small static theme with no JavaScript dependencies. The repository checks the MkDocs build, internal links, OpenAPI contract, and example payloads. A separate Vale configuration applies the Google style package to the API page and the Microsoft package to the help page. Vale flags wording for review; it doesn’t verify the API, CLI, or UI.

The intended Git workflow is a branch per change, a diff review, and a merge only after checks pass. The GitHub Pages workflow builds and deploys the site from `main`; pull requests build without publishing.

- [MkDocs build and deployment](https://www.mkdocs.org/user-guide/deploying-your-docs/)
- [GitHub Pages custom workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
- [Vale configuration](https://vale.sh/docs/vale-ini)
