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
