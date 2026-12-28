"""Check generated pages, links and examples in a trusted checkout."""
from pathlib import Path
from html import unescape
from urllib.parse import unquote
import re
import subprocess
import sys

docs = Path("docs")
pages = {p.name: p.read_text() for p in docs.glob("*.html")}
assert "index.html" in pages and "labs.html" in pages
for asset in Path("assets").rglob("*"):
    if asset.is_file():
        assert (docs / asset.relative_to("assets")).read_bytes() == asset.read_bytes(), asset
for url in re.findall(r'url\("([^"]+)"\)', (docs/"book.css").read_text()):
    assert (docs / url).is_file(), url
examples = questions = 0
for name, page in pages.items():
    ids = re.findall(r'\sid="([^"]+)"', page)
    assert len(set(ids)) == len(ids), f"duplicate IDs in {name}"
    assert 'class="math inline"' not in page, f"unconverted math in {name}"
    for path in re.findall(r'(?:href|src)="([^"]+)"', page):
        if path.startswith(("https://", "http://")):
            continue
        target, _, anchor = path.partition('#')
        target = target or name
        assert (docs / target).is_file(), (name, path)
        if anchor:
            assert f'id="{unquote(anchor)}"' in pages[target], (name, path)
    for js in re.findall(r"<script>(.*?)</script>", page, re.S):
        subprocess.run(["node", "--check"], input=js, text=True, check=True)
    snippets = re.findall(r'<pre class="python"><code>(.*?)</code>', page, re.S)
    if name not in ("labs.html", "latest.html"):
        assert len(snippets) == page.count('class="lab"') > 0, name
        assert page.count('class="question"') > 0, name
    for py in snippets:
        subprocess.run([sys.executable, "-I", "-c", unescape(py)], check=True, timeout=10)
    examples += len(snippets)
    questions += page.count('class="question"')
for path in docs.glob("*.js"):
    subprocess.run(["node", "--check", str(path)], check=True)
assert examples == pages["labs.html"].count('class="lablink"')
print(f"Checked {len(pages)-2} chapters, {examples} experiments and {questions} questions.")
