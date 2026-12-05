from pathlib import Path
import re
import tomllib
from urllib.parse import unquote, urlsplit

root = Path(__file__).resolve().parent
project = tomllib.loads((root / "zensical.toml").read_text(encoding="utf-8"))["project"]
docs = root / project["docs_dir"]

def nav_paths(node):
    if isinstance(node, str):
        yield node
    elif isinstance(node, dict):
        for value in node.values():
            yield from nav_paths(value)
    elif isinstance(node, list):
        for item in node:
            yield from nav_paths(item)

pages = set(nav_paths(project["nav"]))
actual = {p.relative_to(docs).as_posix() for p in docs.rglob("*.md")}
assert pages == actual, (pages - actual, actual - pages)
links = 0
for page in docs.rglob("*.md"):
    text = page.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)]+)\)", text):
        uri = urlsplit(target)
        if uri.scheme or uri.netloc or not uri.path:
            continue
        dest = (page.parent / unquote(uri.path)).resolve()
        assert dest.is_file() and dest.is_relative_to(docs.resolve()), (page, target)
        links += 1
print(f"{len(pages)} pages; {links} relative links checked.")

# Numbered scientific captions belong to the worked example; navigation tables remain unnumbered.
tables = figures = 0
for page in sorted(docs.rglob("*.md")):
    text = page.read_text(encoding="utf-8")
    for kind in ("table", "figure"):
        matches = list(re.finditer(rf'class="{kind}-caption" id="{kind}-(\d+)"', text))
        assert [int(m.group(1)) for m in matches] == list(range(1, len(matches)+1)), (page, kind)
        for m in matches:
            assert f"{kind.title()} {m.group(1)}" in text[:m.start()], (page, kind, m.group(1))
        if kind == "table":
            count = len(re.findall(r"(?m)^\|[^\n]+\|\n\|[ :|-]+\|$", text))
            if page.relative_to(docs).as_posix() == "start/first-model.md":
                assert count == len(matches), (page, count, len(matches))
            else:
                assert not matches, (page, "Navigation tables do not need numbers")
            tables += len(matches)
        else:
            count = len(re.findall(r"!\[[^\]]*\]\([^)]+\)", text))
            assert count == len(matches), (page, count, len(matches))
            figures += count
example = (docs / "start/first-model.md").read_text(encoding="utf-8")
assert re.findall(r"\\tag\{(\d+)\}", example) == ["1", "2", "3", "4", "5"]
assert "<sub>" not in example and "<sup>" not in example
assert project["markdown_extensions"]["pymdownx"]["arithmatex"]["generic"] is True
assert "javascripts/mathjax.js" in project["extra_javascript"]
assert (docs / "javascripts/mathjax.js").is_file()
assert tables == 2 and figures == 2
print(f"{tables} scientific table captions; {figures} figure captions; 5 numbered equations checked.")

# Learning materials link to whole case repositories, not separate notebooks.
from html.parser import HTMLParser

class ResourceLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.links.append(dict(attrs).get("href", ""))

learning = (docs / "community/learning.md").read_text(encoding="utf-8")
parser = ResourceLinks()
parser.feed(learning)
expected = {"https://github.com/BaMFAHub/" + name for name in (
    "BaMFA-Aluminium", "BaMFA-Construction-Aggregates", "BaMFA-Wood-Cycle"
)}
assert expected <= set(parser.links)
assert ".ipynb" not in learning and "class=\"resource-grid\"" in learning
print("3 case study repository links checked.")
