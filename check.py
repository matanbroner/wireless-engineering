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
    assert not re.search(r'<span class="math (?:inline|display)">', page), f"unconverted math in {name}"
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
    if name.startswith("day-") or name=="index.html":
        figures = re.findall(r'<figure class="plate" id="(fig-[^"]+)">',page)
        assert figures, f"missing figure in {name}"
        for key in figures:
            assert f'href="{name}#{key}"' in pages['figures.html'], (name,key)
        assert page.count('<figcaption>') == len(figures)
    if name.startswith("day-"):
        assert len(snippets) == page.count('class="lab"') > 0, name
        assert page.count('class="question"') > 0, name
    grids = re.findall(r'<script type="application/json">(.*?)</script>',page,re.S)
    if grids:
        import json
        assert len(grids)==len(snippets)==3
        for src, val in zip(snippets, grids):
            data = json.loads(val)
            scope = {}
            exec(unescape(src).split('\nx, y = ')[0],scope)
            for ix in [0,data['x']['initial'],-1]:
                for iy in [0,data['y']['initial'],-1]:
                    output = scope['measure'](data['x']['values'][ix],data['y']['values'][iy])
                    assert abs(output-data['rows'][iy][ix]) < max(1,abs(output))*1e-7
    for py in snippets:
        subprocess.run([sys.executable, "-I", "-c", unescape(py)], check=True, timeout=10)
    examples += len(snippets)
    questions += page.count('class="question"')
for path in docs.glob("*.js"):
    subprocess.run(["node", "--check", str(path)], check=True)
assert examples == pages["labs.html"].count('class="lablink"')
chapters = sum(name.startswith("day-") for name in pages)
print(f"Checked {chapters} chapters, {examples} experiments and {questions} questions.")
subprocess.run(["node", "tests/geometry.cjs"],check=True)
