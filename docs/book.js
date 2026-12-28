const $ = selector => document.querySelector(selector)
const all = selector => Array.from(document.querySelectorAll(selector))
const root = document.documentElement
const day = document.body.dataset.day
const mobile = matchMedia('(max-width: 900px)')
const dark = matchMedia('(prefers-color-scheme: dark)')

function get(key) {
  try { return localStorage.getItem('rf-' + key) } catch { return null }
}
function save(key, value) {
  try { localStorage.setItem('rf-' + key, value) } catch {}
}

function showMenu(open) {
  document.body.classList.toggle('opened', mobile.matches && open)
  if (!mobile.matches) {
    root.classList.toggle('collapsed', !open)
    save('sidebar', open ? 'visible' : 'hidden')
  }
  $('#menu').setAttribute('aria-expanded', String(open))
  $('.page').inert = mobile.matches && open
  if (open && mobile.matches) $('#dismiss').focus()
}
function initMenu() {
  showMenu(!mobile.matches && get('sidebar') !== 'hidden')
  const current = $('nav [aria-current]')
  if (current && current.offsetTop > innerHeight - 100) $('#sidebar').scrollTop = current.offsetTop - 80
}
initMenu()
mobile.addEventListener('change', initMenu)
$('#menu').onclick = () => showMenu($('#menu').getAttribute('aria-expanded') !== 'true')
$('#shade').onclick = $('#dismiss').onclick = () => { showMenu(false); $('#menu').focus() }
all('nav a').forEach(a => a.onclick = () => { if (mobile.matches) showMenu(false) })
$('#print').onclick = () => window.print()
let openedForPrint = []
window.addEventListener('beforeprint', () => {
  for (const item of all('details.code:not([open]), details.illustration:not([open])')) {
    item.open = true
    openedForPrint.push(item)
  }
})
window.addEventListener('afterprint', () => {
  for (const item of openedForPrint) item.open = false
  openedForPrint = []
})

const themeButton = $('#theme'), themes = $('#themes')
function applyTheme(value) {
  root.dataset.mode = value
  root.classList.toggle('night', value === 'auto' && dark.matches)
  for (const option of all('[data-choice]')) {
    option.setAttribute('aria-pressed', String(option.dataset.choice === value))
  }
}
function showThemes(open) {
  themes.hidden = !open
  themeButton.setAttribute('aria-expanded', String(open))
}
applyTheme(root.dataset.mode || 'light')
dark.addEventListener('change', () => applyTheme(root.dataset.mode))
themeButton.onclick = () => showThemes(themes.hidden)
all('[data-choice]').forEach(option => option.onclick = () => {
  applyTheme(option.dataset.choice)
  save('mode', option.dataset.choice)
  showThemes(false)
  themeButton.focus()
})
document.addEventListener('click', event => {
  if (!event.target.closest('#theme, #themes')) showThemes(false)
})

const complete = $('.complete')
function progress() {
  let count = 0
  for (const a of all('nav [data-day]')) {
    const done = get('done-' + a.dataset.day) === '1'
    if (done) count++
    a.classList.toggle('done', done)
  }
  $('#done').textContent = count + ' of ' + document.body.dataset.count + ' chapters'
  if (complete) complete.checked = get('done-' + day) === '1'
  all('.check input').forEach((x,i) => {
    const key = 'check-' + day + '-' + i
    x.checked = get(key) === '1'
    x.onchange = () => save(key, x.checked ? '1' : '0')
  })
}
if (complete) complete.onchange = () => {
  save('done-' + day, complete.checked ? '1' : '0')
  progress()
}
progress()
window.addEventListener('storage', progress)

all('.copy').forEach(button => button.onclick = async () => {
  const code = button.nextElementSibling
  try {
    await navigator.clipboard.writeText(code.textContent)
    button.textContent = 'Copied'
  } catch {
    window.getSelection().selectAllChildren(code)
    button.textContent = 'Selected'
  }
  setTimeout(() => button.textContent = 'Copy', 1600)
})

const find = $('#find'), field = $('#find input'), searchButton = $('#search')
let beforeSearch = 0
function results() {
  const box = $('#results'), query = field.value.trim().toLowerCase()
  box.replaceChildren()
  if (!query) return
  const hits = entries.filter(([t,l,x,i]) =>
    query.split(/\s+/).every(word => (t+' '+x+' chapter '+i+' day '+i).toLowerCase().includes(word)))
  hits.sort((a,b) => Number(b[0].toLowerCase().includes(query)) - Number(a[0].toLowerCase().includes(query)))
  for (const [title, url, text, i] of hits) {
    const a = document.createElement('a'), sub = document.createElement('small')
    a.href = url
    a.textContent = title
    sub.textContent = i > 0 ? 'Chapter ' + i + ' · ' + entries.find(e => e[3] === i)[0] : 'Field reference'
    a.append(sub)
    a.onclick = () => showSearch(false, false)
    box.append(a)
  }
  if (!hits.length) box.textContent = 'No results found.'
}
function showSearch(open, restore=true) {
  if (open && find.hidden) beforeSearch = scrollY
  find.hidden = !open
  searchButton.setAttribute('aria-expanded', String(open))
  if (open) {
    window.scrollTo(0,0)
    field.focus()
    field.select()
  } else if (restore) {
    searchButton.focus({preventScroll:true})
    window.scrollTo(0,beforeSearch)
  }
}
searchButton.onclick = () => showSearch(find.hidden)
$('#clear').onclick = () => showSearch(false)
field.oninput = results
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') {
    if (!themes.hidden) { showThemes(false); themeButton.focus() }
    else if (document.body.classList.contains('opened')) $('#dismiss').click()
    else if (!find.hidden) showSearch(false)
    return
  }
  if (e.key === 'Enter' && field === document.activeElement) $('#results a')?.click()
  if (e.target.matches('input,textarea,select,[contenteditable]') || e.altKey || document.body.classList.contains('opened')) return
  if (e.ctrlKey || e.metaKey) {
    if (e.key !== 'k') return
  } else if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') {
    if (!e.repeat && themes.hidden && find.hidden) $(e.key === 'ArrowLeft' ? '.prev' : '.next')?.click()
    return
  } else if (e.key !== '/' && e.key.toLowerCase() !== 's') return
  e.preventDefault()
  showThemes(false)
  showSearch(true)
})

const links = all('.sections a')
const headings = links.map(a => document.getElementById(decodeURIComponent(a.hash.slice(1))))
function highlight() {
  const index = headings.findLastIndex(h => h && h.getBoundingClientRect().top <= 90)
  links.forEach((a, i) => a.classList.toggle('current', i === index))
}
window.addEventListener('scroll', highlight, {passive:true})
highlight()
