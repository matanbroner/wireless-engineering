from pathlib import Path
import json,html,re,subprocess,datetime
out=Path('docs')
out.mkdir(exist_ok=True)
for asset in Path("assets").glob("book.*"):
    (out/asset.name).write_bytes(asset.read_bytes())
course=json.loads(Path('course.json').read_text())
days=[i for i,row in enumerate(course,1) if len(row)>=4]
def link(i):return 'index.html' if i==1 else f'day-{i:02}.html'
def icon(k):
    paths={'wave':'M2 12h3m2-5v10m4-14v18m4-15v12m4-9v6m3-3h1','search':'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0ZM15 15l6 6','labs':'M9 3h6M10 3v7L4 19q-.9 2 1.5 2h13q2.4 0 1.5-2l-6-9V3M7 15h10','theme':'M21 13A9 9 0 1 1 11 3a8 8 0 0 0 10 10Z','menu':'M3 6h18M3 12h18M3 18h18','clock':'M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0ZM12 7v5l3 2','book':'M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14','list':'M8 6h13M8 12h13M8 18h13M3 6h.2M3 12h.2M3 18h.2','close':'m6 6 12 12M6 18 18 6'}
    return f'<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{paths[k]}"/></svg>'
def md(s):
    return subprocess.check_output(['pandoc','-f','markdown-smart-markdown_in_html_blocks','-t','html5','--mathml','--no-highlight','--wrap=none'],input=s.strip().encode()).decode().strip()
def esc(s):return html.escape(s,quote=True)
def simple(s):return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',s))).strip()
def path_title(i):return esc(course[i-1][1])
pages={};search=[];labs=[]
for i in days:
    group,title,desc,date=course[i-1]
    raw=Path(f'lessons/{i:02}.md').read_text()
    def quiz(m):
        rows=[l.split('|',1) for l in m[1].strip().splitlines() if l.strip()]
        return '\n\n'+'\n'.join(f'<details class="question"><summary>{j}. {esc(q)}</summary><p>{esc(a)}</p></details>' for j,(q,a) in enumerate(rows,1))+'\n\n'
    raw=re.sub(r'@quiz\n(.*?)\n@end',quiz,raw,flags=re.S)
    raw=re.sub(r'^@lab (\d+)',r'<div data-lab="\1"></div>',raw,flags=re.M)
    raw=re.sub(r'^@check (.*)',lambda m:'<label class="check"><input type="checkbox">'+esc(m[1])+'</label>\n',raw,flags=re.M)
    content=md(raw).replace("<table",'<div style="overflow-x:auto"><table').replace("</table>", "</table></div>").replace('<p><math display="block"','<p class="math display"><math display="block"')
    toc=re.findall(r'<h2 id="(.*?)">(.*?)</h2>',content)
    search.append([title,link(i),desc,i])
    for section in re.split(r'<h2 id="',content)[1:]:
        key,heading,body=re.match(r'(.*?)">(.*?)</h2>(.*)',section,re.S).groups()
        search.append([simple(heading),link(i)+'#'+key,simple(re.sub(r'<pre.*?</pre>','',body,flags=re.S)),i])
    def insert(m):
        n=int(m[1]);lab=Path(f'labs/{i:02}-{n}.html').read_text()
        label=re.search(r'<h3>([^<]+)</h3>',lab)[1]
        labs.append([i,n,label]);return f'<div class="lab" id="lab-{n}"><div class="tag">{icon("labs")} Experiment {n}</div>{lab}</div>'
    content=re.sub(r'<div data-lab="(\d+)">\s*</div>',insert,content)
    assert '@lab' not in content and 'data-lab=' not in content and len(toc)>2
    content=re.sub(r'<pre class="(\w+)">.*?</pre>',lambda m:f'<details class="code"><summary>{"C++" if m[1]=="cpp" else "Python"} code</summary><button class="copy">Copy</button>'+m[0]+'</details>',content,flags=re.S)
    meta=f'<div class="meta">{icon("clock")} 15–20 min <b>·</b> {icon("labs")} {len([l for l in labs if l[0]==i])} labs <b>·</b> {datetime.date.fromisoformat(date):%b %d, %Y}</div>'
    end=f'<button class="complete" aria-pressed="false">Mark lesson complete</button><div class="footnav">'
    if i>1:end+=f'<a href="{link(i-1)}"><small>Previous · Day {i-1:02}</small>{path_title(i-1)}</a>'
    if i+1 in days:end+=f'<a href="{link(i+1)}"><small>Next · Day {i+1:02}</small>{path_title(i+1)}</a>'
    elif i<len(course):end+=f'<div><small>Coming next</small>{path_title(i+1)}</div>'
    pages[i]=(title,desc,esc(group)+'<span>/</span> Day '+f'{i:02}',meta,content+end+'</div>',toc)
lablist='';labtoc=[]
for i in days:
    lablist+=f'<h2 id="day-{i}">{path_title(i)}</h2>';labtoc.append((f'day-{i}',f'Day {i:02}'))
    for d,n,l in labs:
        if d==i:
            lablist+=f'<a class="lablink" href="{link(i)}#lab-{n}">{icon("labs")}{esc(l)}</a>'
            search.append([l,link(i)+f'#lab-{n}','Interactive lab · '+course[i-1][1],i])
pages[0]=('All labs',f'{len(labs)} interactive experiments from {len(days)} lessons. Open any experiment in its chapter to run it or inspect the Python.','Wireless Engineering <span>/</span> Lab index','',lablist,labtoc)
(out/'search.js').write_text('const entries='+json.dumps(search,ensure_ascii=False))
for i,(title,desc,crumbs,meta,body,toc) in pages.items():
    nav='';last=''
    for j,row in enumerate(course,1):
        if row[0]!=last:
            if j==len(days)+1:nav+='<div class="group">Coming up</div>'
            elif j in days:nav+=f'<div class="group">{esc(row[0])}</div>'
            last=row[0]
        elif j==len(days)+1:nav+='<div class="group">Coming up</div>'
        inner=f'<span>{j:02}</span>{path_title(j)}'
        if j in days:
            active='aria-current="page"' if i==j else ''
            nav+=f'<a data-day="{j}" href="{link(j)}" {active}>{inner}</a>'
        else:nav+=f'<div class="soon">{inner}</div>'
    toc_html=''.join(f'<a href="#{key}">{val}</a>' for key,val in toc)
    outpath=out/(link(i) if i else 'labs.html')
    outpath.write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{esc(desc)}"><title>{esc(title)} · Wireless Engineering</title><link rel="stylesheet" href="book.css"><script>try{{document.documentElement.dataset.mode=localStorage.getItem("rf-mode")||"light"}}catch{{}}</script></head>
<body data-day="{i}" data-count="{len(course)}"><header><div class="bar"><button class="mobile" id="menu" aria-label="Course contents">{icon("menu")}</button><a class="brand" href="index.html">{icon("wave")}Wireless Engineering</a><button id="search" aria-label="Search textbook">{icon("search")}<span>Search textbook</span><kbd>/</kbd></button><a class="labindex" href="labs.html" aria-label="All labs">{icon("labs")}<span>All labs</span></a><button id="theme" aria-label="Toggle day and night theme">{icon("theme")}</button></div></header>
<div class="shell"><div id="shade"></div><aside><div class="progress"><strong>Course progress</strong><span id="done"></span><progress value="0" max="{len(course)}"></progress><small style="grid-column:1/-1">Saved on this device</small></div><a class="latest" href="latest.html">Latest · Day {days[-1]:02} {icon("book")}</a><nav aria-label="Chapters">{nav}</nav></aside>
<main><div class="crumbs">{crumbs}</div><h1>{esc(title)}</h1><p class="lead">{esc(desc)}</p>{meta}
<details class="local"><summary>{icon('list')} On this page</summary>{toc_html}</details>
<article>{body}</article></main>
<div class="toc"><strong>{icon('list')} On this page</strong>{toc_html}</div></div>
<dialog><div class="find">{icon('search')}<input type="search" placeholder="Search lessons and labs" aria-label="Search lessons and labs"><button aria-label="Close">{icon('close')}</button></div><div id="results"></div></dialog>
<script src="search.js"></script><script src="book.js"></script></body></html>''')
latest = link(days[-1])
(out/"latest.html").write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="refresh" content="0;url={latest}">
<title>Latest lesson · Wireless Engineering</title></head>
<body><a href="{latest}">Day {days[-1]:02} · {path_title(days[-1])}</a></body></html>""")
print(len(days),'chapters,',len(labs),'labs')
