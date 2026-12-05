"""Check the generated website and preserve existing public page addresses."""
from pathlib import Path
from html import escape
from html.parser import HTMLParser
import json
import re
import tomllib

root = Path(__file__).resolve().parent
project = tomllib.loads((root / "zensical.toml").read_text(encoding="utf-8"))["project"]
site = root / project["site_dir"]

def paths(node):
    if isinstance(node, str):
        yield node
    elif isinstance(node, dict):
        for value in node.values():
            yield from paths(value)
    elif isinstance(node, list):
        for value in node:
            yield from paths(value)

def output_path(source):
    p = Path(source)
    return p.with_suffix(".html") if p.name == "index.md" else p.with_suffix("") / "index.html"

pages = {output_path(p) for p in paths(project["nav"])}
for page in pages:
    assert (site / page).is_file(), f"Missing generated page: {page}"
for asset in project.get("extra_css", []):
    assert (site / asset).is_file(), f"Missing generated stylesheet: {asset}"
for asset in project.get("extra_javascript", []):
    if not asset.startswith(("https://", "http://")):
        assert (site / asset).is_file(), f"Missing generated script: {asset}"
for asset in ["first-model.ipynb", "first-model-requirements.txt", "first-model-results.png", "first-model-predictive.png"]:
    assert (site / "assets/tutorials" / asset).is_file(), f"Missing tutorial asset: {asset}"
about = (site / "about/index.html").read_text(encoding="utf-8")
assert "contributors-grid" in about and "Imperial College London" not in about, "Contributors layout or affiliation not updated"
assert project["copyright"] in (site / "index.html").read_text(encoding="utf-8"), "Footer credit missing"

class PageIDs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == "id":
                self.ids.add(value)

# Verify that captions and math markup survive the site build.
for source in paths(project["nav"]):
    raw = (root / project["docs_dir"] / source).read_text(encoding="utf-8")
    html = (site / output_path(source)).read_text(encoding="utf-8")
    parser = PageIDs()
    parser.feed(html)
    captions = set(re.findall(r'class="(?:table|figure)-caption" id="([^"]+)"', raw))
    assert captions <= parser.ids, f"Missing captions in {source}: {captions - parser.ids}"
    if source == "start/first-model.md":
        assert "arithmatex" in html, "Math rendering extension did not process the tutorial"
        for number in range(1, 6):
            assert rf"\tag{{{number}}}" in html, f"Missing equation tag {number}"
        assert "mathjax.js" in html, "MathJax configuration missing"

# The resource overview must retain its responsive layout and repository links.
learning = (site / "community/learning/index.html").read_text(encoding="utf-8")
assert 'class="resource-grid"' in learning, "Learning resources layout missing"
for repo in ("BaMFA-Aluminium", "BaMFA-Construction-Aggregates", "BaMFA-Wood-Cycle"):
    assert f"https://github.com/BaMFAHub/{repo}" in learning, f"Missing repository link: {repo}"

# Preserve fragments used in the original HTML website.
for page, expected in {
    "about/index.html": {"contact"},
    "publications/index.html": {"aluminium", "aggregates", "wood", "cement"},
}.items():
    parser = PageIDs()
    parser.feed((site / page).read_text(encoding="utf-8"))
    assert expected <= parser.ids, f"Missing legacy anchors in {page}: {expected - parser.ids}"

redirects = {
    "about.html": "about/",
    "software.html": "software/",
    "publications.html": "publications/",
    "user-guide.html": "user-guide/",
}
for old, new in redirects.items():
    assert (site / new / "index.html").is_file(), new
    target = escape(new, quote=True)
    canonical = escape(project["site_url"] + new, quote=True)
    # Keep old fragment links, including about.html#contact, when JavaScript is available.
    js = json.dumps(new)
    (site / old).write_text(
        '<!doctype html>\n<html lang="en-GB"><head><meta charset="utf-8">'
        f'<title>BaMFAHub</title><link rel="canonical" href="{canonical}">'
        f'<meta http-equiv="refresh" content="0; url={target}">'
        f'<script>location.replace({js} + location.hash);</script></head>'
        f'<body><p>Continue to <a href="{target}">BaMFAHub</a>.</p></body></html>\n',
        encoding="utf-8",
    )
print(f"{len(pages)} generated pages checked; {len(redirects)} legacy redirects written.")
