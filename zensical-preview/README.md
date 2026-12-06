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

Edit the Markdown source rather than the generated HTML. The user guide page (`docs/user-guide.md`) is the central publication and section overview. After release, replace the publication status with the version, published PDF link, DOI, and citation. Verify section references against the published guide before deployment. The draft manuscript is not part of this repository.

## First BaMFA model

The teaching notebook follows the notation and likelihood structure of Wang et al. (2024), including the design matrix convention in the aluminium implementation. Its separate Python 3.11 requirements are in `docs/assets/tutorials/first-model-requirements.txt`. The static figures are numerical reference results from the same small posterior, using Gaussian conditioning followed by rejection sampling with the truncated likelihood normalisation factors. This is not the untruncated Gaussian comparison model in Supporting Information S8. `python check_tutorial_reference.py` regenerates the figures in an environment with NumPy, SciPy, Matplotlib, and nbformat. The notebook itself uses PyMC and NUTS. Execute it in the specified environment before publishing the tutorial.

Equations use LaTeX with MathJax. Number scientific figures, tables, and equations within worked examples; resource and navigation tables remain unnumbered. References to equation numbers in Wang et al. (2024) identify that paper explicitly. MathJax 3.2.2 is loaded from jsDelivr when a browser opens the site.

Use “to” for section ranges in prose and a hyphen for compact section indexes, and an en dash for page ranges in references. Avoid em dashes as sentence separators. Preserve mathematical minus signs, identifiers, and official publication titles.

Use the Oxford comma in lists of three or more items. Repository names use roman type. Preserve published article titles.
