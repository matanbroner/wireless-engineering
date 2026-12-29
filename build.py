"""Build the textbook and interactive labs for GitHub Pages."""
from pathlib import Path
from figures import drawings, figure
from sweeps import prepare, REFERENCES
import html
import json
import re
import shutil
import subprocess

out = Path('docs')
out.mkdir(exist_ok=True)
shutil.copytree("assets", out, dirs_exist_ok=True)
course = json.loads(Path('course.json').read_text())
days = [i for i, row in enumerate(course, 1) if len(row) >= 4]
repo = 'https://github.com/matanbroner/wireless-engineering'


def link(i):
    return f'day-{i:02}.html'


def icon(k):
    paths = {
        'menu': 'M3 5h18M3 12h18M3 19h18',
        'brush': 'M9 14c1.5-3.5 9-11 11-11s-2 7-8 13zM8 15c-5-1-2 4-6 5 5 2 10 0 9-3',
        'search': 'M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0M15 15l6 6',
        'print': 'M6 8V3h12v5M6 17H2V8h20v9h-4M6 14h12v7H6zM17 11h1',
        'source': 'M7 6l-6 6 6 6M17 6l6 6-6 6M14 3l-4 18',
        'prev': 'M16 4l-8 8 8 8',
        'next': 'M8 4l8 8-8 8',
        'close': 'M5 5l14 14M5 19L19 5',
    }
    return (f'<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" '
            f'fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" '
            f'stroke-linejoin="round"><path d="{paths[k]}"/></svg>')


def section_links(s):
    return re.sub(r'<(h[23]) id="([^"]+)">(.*?)</\1>',
                  r'<\1 id="\2"><a href="#\2">\3</a></\1>', s)


def code_block(m):
    lang = "C++" if m[1] == "cpp" else "Python"
    return (f'<details class="code"><summary>View {lang}</summary>'
            f'<button class="copy" aria-label="Copy {lang}">Copy</button>'
            f'{m[0]}</details>')


def md(s):
    return subprocess.check_output(['pandoc','-f','markdown-smart-markdown_in_html_blocks','-t','html5','--mathml','--no-highlight','--wrap=none'],input=s.strip().encode()).decode().strip()


figure_list = []


def illustrated(raw, chapter):
    figures = []
    def place(m):
        number = len(figures)+1
        figures.append(figure(m[1], chapter, number, m[2]))
        figure_list.append((chapter, number, m[1], figures[-1]))
        return f'<div data-plate="{len(figures)}"></div>'
    raw = re.sub(r'^@figure ([a-z_]+) (.+)$', place, raw, flags=re.M)
    html = md(raw)
    assert html.count('data-plate=') == len(figures) and '@figure' not in html
    return re.sub(r'<div data-plate="(\d+)">\s*</div>',lambda m:figures[int(m[1])-1],html)

def esc(s):return html.escape(s,quote=True)
def simple(s):return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',s))).strip()
def path_title(i):return esc(course[i-1][1])
pages={};search=[];labs=[]
for i in days:
    group,title,desc,date=course[i-1]
    raw=Path(f'lessons/{i:02}.md').read_text()
    raw, sweeps = prepare(raw, i)
    def quiz(m):
        rows=[l.split('|',1) for l in m[1].strip().splitlines() if l.strip()]
        return '\n\n'+'\n'.join(f'<details class="question"><summary>{j}. {esc(q)}</summary><p>{esc(a)}</p></details>' for j,(q,a) in enumerate(rows,1))+'\n\n'
    raw=re.sub(r'@quiz\n(.*?)\n@end',quiz,raw,flags=re.S)
    raw=re.sub(r'^@lab (\d+)',r'<div data-lab="\1"></div>',raw,flags=re.M)
    raw=re.sub(r'^@check (.*)',lambda m:'<label class="check"><input type="checkbox">'+esc(m[1])+'</label>\n',raw,flags=re.M)
    content=illustrated(raw, i).replace("<table",'<div style="overflow-x:auto"><table').replace("</table>", "</table></div>").replace('<p><math display="block"','<p class="math display"><math display="block"')
    toc=re.findall(r'<h2 id="(.*?)">(.*?)</h2>',content)
    search.append([title,link(i),desc,i])
    intro = content.split('<h2 id="')[0]
    if intro.strip():
        search[-1][2] += ' ' + simple(intro)
    for section in re.split(r'<h2 id="',content)[1:]:
        key,heading,body=re.match(r'(.*?)">(.*?)</h2>(.*)',section,re.S).groups()
        search.append([simple(heading),link(i)+'#'+key,simple(re.sub(r'<pre.*?</pre>','',body,flags=re.S)),i])
    def insert(m):
        n=int(m[1]);lab=sweeps.get(n) or Path(f'labs/{i:02}-{n}.html').read_text()
        label=re.search(r'<h3>([^<]+)</h3>',lab)[1]
        # In the index, pair a sweep's readout (e.g. "Difference (dB)")
        # with the question it answers. The first five chapters have named labs.
        topic = ''
        if n in sweeps:
            preceding = re.findall(r'<h2 id="[^"]+">(.*?)</h2>', content[:m.start()])
            if preceding:
                topic = simple(preceding[-1])
        labs.append([i,n,label,topic])
        return f'<div class="lab" id="lab-{n}">{lab.replace("<h3>", "<h3>Experiment " + str(n) + ". ", 1)}</div>'
    content=re.sub(r'<div data-lab="(\d+)">\s*</div>',insert,content)
    assert '@lab' not in content and 'data-lab=' not in content and len(toc)>2
    content = re.sub(r'<pre class="(\w+)">.*?</pre>', code_block, content, flags=re.S)
    assert len(sweeps) == 3 if i > 5 else not sweeps
    content += f'''<div class="end">
<label><input type="checkbox" class="complete"> Mark chapter complete</label>
<small>Chapter {i} · 15–20 min</small></div>'''
    if i < len(course):
        content += f'<p><a href="{link(i+1)}">Next chapter — {path_title(i+1)}</a></p>'
    else:
        content += '<p><a href="reference.html">Review the field reference</a> · <a href="index.html">Contents</a></p>'
    if i == days[-1] and i < len(course):
        content += f'<p>Coming next — {path_title(i+1)}</p>'
    pages[i] = (title, desc, content, toc)

lablist = ''
labtoc = []
for i in days:
    lablist += f'<h2 id="day-{i}">{i}. {path_title(i)}</h2><ol>'
    labtoc.append((f'day-{i}', f'Chapter {i}'))
    for d, n, label, topic in labs:
        if d == i:
            url = link(i) + f'#lab-{n}'
            name = topic or label
            readout = f' <small>· {esc(label)}</small>' if topic else ''
            lablist += f'<li><a class="lablink" href="{url}">{esc(name)}</a>{readout}</li>'
            search.append([name, url, 'Interactive lab · ' + label + ' · ' + course[i-1][1], i])
    lablist += '</ol>'
pages[0] = ('Lab index', f'{len(labs)} experiments in {len(days)} chapters. '
            'Choose a question to try it in your browser. Open View Python below the plot to see the calculation.', lablist, labtoc)
contents = illustrated(Path('preface.md').read_text(), 0)
last = None
for j in days:
    group = course[j-1][0]
    if group != last:
        if last:
            contents += '</ol>'
        contents += f'<h3 id="part-{j}">{esc(group)}</h3><ol start="{j}">'
        last = group
    contents += f'<li><a href="{link(j)}">{path_title(j)}</a></li>'
contents += '</ol><p><a href="reference.html">Appendix · Formula sheet, glossary and references</a></p>'
pages[-1] = ('Wireless Engineering', 'An Interactive Introduction for Systems Software Engineers', contents, [])
ref = md(Path('reference.md').read_text())
ref += '<ol>' + ''.join(f'<li><a href="{esc(url)}">{esc(label)}</a></li>' for label,url in REFERENCES) + '</ol>'
ref = ref.replace('<table', '<div style="overflow-x:auto"><table').replace('</table>','</table></div>')
pages[-2] = ('Field reference', 'Diagnostics, formulas, terminology and further reading', ref, [])
search.append(['Field reference','reference.html','Glossary and formulas',-2])
for section in re.split(r'<h2 id="',ref)[1:]:
    key,heading,body=re.match(r'(.*?)">(.*?)</h2>(.*)',section,re.S).groups()
    search.append([simple(heading),'reference.html#'+key,simple(body),-2])


# A reader can open the drawing here or go straight to the argument in the chapter.
figure_index = ''
part = None
for chapter, n, key, markup in sorted(figure_list):
    group = course[chapter-1][0] if chapter else 'Preface'
    if group != part:
        part = group
        figure_index += f'<h2 id="group-{chapter}">{esc(part)}</h2>'
    page = link(chapter) if chapter else 'index.html'
    href = page + '#fig-' + key.replace('_','-')
    name = drawings[key].title
    label = f'{chapter}.{n} ' if chapter else ''
    illustration = markup.replace('href="#fig-', f'href="{page}#fig-')
    target = f'Chapter {chapter}' if chapter else 'Preface'
    figure_index += (f'<details class="illustration"><summary>{label}{esc(name)}</summary>'
                     f'{illustration}<a href="{href}">Read in {target}</a></details>')
    if chapter:
        search.append([f'Figure {label}· {name}', href, simple(markup), chapter])
pages[-3] = ('List of figures', 'Open a drawing to see its caption and follow the link to the explanation.', figure_index, [])

(out/'search.js').write_text('const entries=' + json.dumps(search, ensure_ascii=False))


def sidebar(current):
    items = []
    for number, path, label in [(-1,'index.html','Title and contents'),(0,'labs.html','Lab index'),(-3,'figures.html','List of figures'),(-2,'reference.html','Field reference')]:
        active = 'aria-current="page"' if number == current else ''
        items.append(f'<a href="{path}" {active}>{label}</a>')
    last = None
    for j, row in enumerate(course, 1):
        if row[0] != last:
            items.append(f'<h2>{esc(row[0])}</h2>')
            last = row[0]
        title = f'<b>{j}.</b> {path_title(j)}'
        if j not in days:
            items.append(f'<span class="soon" title="Upcoming lesson">{title}</span>')
            continue
        active = 'aria-current="page"' if j == current else ''
        items.append(f'<a data-day="{j}" href="{link(j)}" {active}>{title}</a>')
        if current == j:
            children = ''.join(f'<a href="#{key}"><b>{j}.{n}.</b> {label}</a>'
                               for n, (key, label) in enumerate(pages[j][3], 1))
            items.append(f'<div class="sections">{children}</div>')
    return '\n'.join(items)


def arrow(i, step):
    j = (0 if i == -1 else i) + step
    if j not in days or i == 0:
        return ''
    direction = 'prev' if step < 0 else 'next'
    label = 'Previous' if step < 0 else 'Next'
    return (f'<a class="arrow {direction}" rel="{direction}" href="{link(j)}" '
            f'aria-label="{label} chapter, {path_title(j)}" title="{path_title(j)}">'
            f'{icon(direction)}<span>{path_title(j)}</span></a>')


themes = ['Auto', 'Light', 'Rust', 'Coal', 'Navy', 'Ayu']
choices = ''.join(f'<button data-choice="{theme.lower()}">{theme}</button>' for theme in themes)
for i, (title, desc, body, toc) in pages.items():
    outpath = out/(link(i) if i > 0 else {-1:"index.html",0:"labs.html",-3:"figures.html",-2:"reference.html"}[i])
    legacy = ''
    if i == -1:
        fragments = re.findall(r' id="([^"]+)"', pages[1][2])
        legacy = '<script>if('+json.dumps(fragments)+'.includes(location.hash.slice(1))) location.replace("day-01.html"+location.hash)</script>'
    outpath.write_text(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">{legacy}
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{esc(desc)}">
<title>{esc(title)}{" - Wireless Engineering" if i != -1 else ""}</title>
<script>
try {{
  const pref = localStorage.getItem('rf-mode') || 'light'
  document.documentElement.dataset.mode = pref === 'dark' ? 'coal' : pref
  if (localStorage.getItem('rf-sidebar') === 'hidden') document.documentElement.classList.add('collapsed')
}} catch {{}}
</script>
<link rel="stylesheet" href="book.css">
</head>
<body data-day="{i}" data-count="{len(course)}">
<a class="skip" href="#main">Skip to content</a>
<div id="shade"></div>
<aside id="sidebar" aria-label="Table of contents">
<button id="dismiss" aria-label="Close chapter list">{icon('close')}</button>
<nav aria-label="Chapters">{sidebar(i)}</nav>
<p class="progress"><span id="done"></span> completed on this device</p>
</aside>
<div class="page">
<header>
<div class="tools">
<button id="menu" title="Toggle table of contents" aria-label="Toggle table of contents" aria-controls="sidebar">{icon('menu')}</button>
<button id="theme" title="Change theme" aria-expanded="false" aria-controls="themes" aria-label="Change theme">{icon('brush')}</button>
<div id="themes" hidden>{choices}</div>
<button id="search" title="Search (S or /)" aria-label="Search this book" aria-expanded="false" aria-controls="find">{icon('search')}</button>
</div>
<a class="book-title" href="index.html">Wireless Engineering</a>
<div class="tools">
<button id="print" title="Print this chapter" aria-label="Print this chapter">{icon('print')}</button>
<a href="{repo}" title="View on GitHub" aria-label="View source on GitHub">{icon('source')}</a>
</div>
</header>
<main id="main">
<div id="find" hidden role="search">
<input type="search" placeholder="Search this book…" aria-label="Search this book">
<button id="clear" aria-label="Close search">{icon('close')}</button>
<div id="results"></div>
</div>
<h1 id="title"><a href="#title">{esc(title)}</a></h1>
{f'<p>{esc(desc)}</p>' if i <= 0 else ''}
<article>{section_links(body)}</article>
<div class="arrows">{arrow(i,-1)}{arrow(i,1)}</div>
</main>
</div>
<script src="search.js"></script><script src="book.js"></script><script src="sweeps.js"></script>
</body></html>''')

latest = link(days[-1])
(out/"latest.html").write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="refresh" content="0;url={latest}">
<title>Final chapter · Wireless Engineering</title></head>
<body><a href="{latest}">Chapter {days[-1]:02} · {path_title(days[-1])}</a></body></html>""")
print(len(days),'chapters,',len(labs),'labs,',len(figure_list),'figures')
