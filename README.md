# portpy.github.io

Source of the PortPy documentation website, https://portpy-project.github.io/portpy.github.io/,
built with [MkDocs](https://www.mkdocs.org/) and [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/).

## Layout

```
mkdocs.yml                 site configuration and navigation
docs/                      Markdown pages
  index.md                 landing page
  getting-started/ concepts/ benchmark/ data/ user-guide/ ecosystem/ community/
  tutorials/index.md       tutorial index; notebooks are synced in at build time
  api/                     mkdocstrings pages (rendered from PortPy docstrings)
  images/ styles/ js/      assets
scripts/sync_portpy.py     copies notebooks and community files from a PortPy checkout
.github/workflows/deploy.yml  builds on pull requests, deploys on push to main
```

Three kinds of content are **generated from the PortPy repository** and must not be edited here:
the tutorial notebooks (`docs/tutorials/notebooks/`), and `docs/community/{changelog,contributing,code-of-conduct}.md`.
They are git-ignored and produced by the sync script.

## Build locally

```bash
pip install -r requirements.txt
# a PortPy checkout next to this repository (../PortPy) or anywhere else
python scripts/sync_portpy.py --portpy ../PortPy
mkdocs serve           # http://127.0.0.1:8000
```

The API reference is rendered from the PortPy source tree. `mkdocs.yml` looks for it at
`portpy_src/` (used in CI) and `../PortPy` (local). If neither exists the API pages fail to build.

## Deploy

Pushing to `main` runs the workflow, which checks out PortPy, syncs, builds, checks the log with
`scripts/check_build_log.py` (fails on missing pages or broken links, ignores PortPy docstring
warnings) and publishes to the `gh-pages` branch. Pull requests only build. Nothing is deployed from a local
machine.

## Conventions

- Audience first: medical physicists, optimization researchers, AI/ML researchers. Define terms on
  first use and link to the Concepts pages.
- Only document what the code does. Planned work is labelled as such or left out.
- Numbers (patient counts, runtimes, scores) come from the NeurIPS 2026 paper or from measurements
  and say so.
- Keep images under `docs/images/`; prefer PNG/JPG under 1 MB, the hero GIF is the exception.
