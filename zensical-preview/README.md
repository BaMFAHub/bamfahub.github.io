# BaMFAHub website

The website uses Zensical with Markdown pages in `docs/` and navigation in `zensical.toml`. Colours are defined in `docs/stylesheets/extra.css`.

## Local preview

From this directory, use Python 3.11 or later:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python check_sources.py
zensical build --clean
python prepare_site.py
python -m http.server 8000 --bind 0.0.0.0 --directory site
```

Open port 8000 in Codespaces. Stop the server with Ctrl+C. The generated `site/` and `.venv/` directories are ignored by Git.

## Publishing

The repository workflow builds the site on the preview branch and on pull requests to main. Only pushes to main or a manual run on main can deploy the generated site to GitHub Pages. Select GitHub Actions as the Pages source in repository settings. The build preserves legacy HTML URLs with redirect pages.

Edit the Markdown source rather than the generated HTML. The user guide page should be updated with the published PDF and DOI after release.
