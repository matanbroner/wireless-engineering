// The graph and the readout share the same Python-generated grid.
for (const section of document.querySelectorAll('.sweep')) {
  const data = JSON.parse(section.querySelector('script').textContent)
  const select = s => section.querySelector(s)
  const svg = select('svg')
  const code = section.closest('.lab').nextElementSibling.querySelector('pre code')
  const source = code.textContent
  const axes = [data.x, data.y]
  const numeric = v => Number(v.toPrecision(5)).toString()
  const cursor = axes.map(a => a.initial)
  let horizontal = 0
  function button(title, act) {
    const b = document.createElement('button')
    b.className = 'btn'
    b.textContent = title
    b.onclick = act
    select('.viz-row').append(b)
    return b
  }
  const controls = axes.map((a, i) => {
    const label = document.createElement('label')
    label.className = 'form-label'
    label.append(a.label)
    const input = document.createElement('input')
    input.type = 'range'
    input.min = a.values[0]
    input.max = a.values.at(-1)
    input.step = Number((a.values[1]-a.values[0]).toPrecision(8))
    input.setAttribute('aria-label', a.label)
    const output = document.createElement('output')
    label.append(output, input)
    select('.controls').append(label)
    input.oninput = () => {
      cursor[i] = Math.round((Number(input.value)-Number(input.min))/Number(input.step))
      render()
    }
    return {output, input}
  })
  const preset = end => {
    cursor[horizontal] = end ? axes[horizontal].values.length-1 : 0
    render()
  }
  const low = button('', () => preset(false))
  const high = button('', () => preset(true))
  button('Swap axes', () => { horizontal = 1-horizontal; render() })
  button('Reset', () => {
    horizontal = 0
    axes.forEach((a,i) => cursor[i] = a.initial)
    render()
  })
  function element(tag, attrs, text) {
    const el = document.createElementNS('http://www.w3.org/2000/svg', tag)
    for (const [k,v] of Object.entries(attrs)) el.setAttribute(k, v)
    if (text !== undefined) el.textContent = text
    svg.append(el)
  }
  function render() {
    const [x,y] = cursor
    const values = axes.map((a,i) => a.values[cursor[i]])
    controls.forEach(({output,input},i) => output.value = input.value = values[i])
    code.textContent = source.replace(/\nx, y = .*?\n/, '\nx, y = '+values.join(', ')+'\n')
    const a = axes[horizontal]
    const series = horizontal ? data.rows.map(row => row[x]) : data.rows[y]
    const index = cursor[horizontal]
    const value = numeric(series[index])
    low.textContent = 'Min '+a.values[0]
    high.textContent = 'Max '+a.values.at(-1)
    select('.readout').textContent = data.label+' = '+value
    if (data.ledger) {
      const t = data.ledger[y][x]
      select('.ledger').textContent = '1,000 slots · '+t.bits_per_RE+' bit/RE · '+t.retries+' retries. Bytes delivered '+t.delivered+', discarded '+t.discarded+', queued '+t.waiting+', in flight '+t.in_flight+'. Efficiency '+numeric(t.bytes_per_RB)+' bytes per RB-slot.'
    }
    const w = Math.max(230, Math.floor(svg.getBoundingClientRect().width))
    const left = 65, right = w-19, top = 16, bottom = 157
    let lo = Math.min(...series), hi = Math.max(...series)
    if (hi === lo) { const pad = Math.max(1, Math.abs(hi)*0.1); hi+=pad; lo-=pad }
    const X = i => left + i*(right-left)/(series.length-1)
    const Y = v => bottom - (v-lo)*(bottom-top)/(hi-lo)
    svg.replaceChildren()
    svg.setAttribute('viewBox','0 0 '+w+' 209')
    svg.setAttribute('aria-label',data.label+' versus '+a.label+'. Selected '+value)
    for (let i=0;i<=4;i++) {
      const v = lo+(hi-lo)*i/4
      const label = Number(v.toPrecision(4)).toString()
      element('line',{x1:left,y1:Y(v),x2:right,y2:Y(v),stroke:'var(--border)'})
      element('text',{x:left-7,y:Y(v)+4,'text-anchor':'end'},label.length>8?v.toExponential(1):label)
    }
    for (const i of new Set([0,Math.floor(series.length/2),series.length-1])) {
      element('text',{x:X(i),y:176,'text-anchor':i===0?'start':i===series.length-1?'end':'middle'},a.values[i])
    }
    element('text',{x:w/2,y:201,'text-anchor':'middle'},a.label)
    element('polyline',{points:series.map((v,i)=>X(i)+','+Y(v)).join(' '),fill:'none',stroke:'var(--viz-series-1)','stroke-width':1.6})
    series.forEach((v,i)=>element('circle',{cx:X(i),cy:Y(v),r:series.length>50?1.2:2,fill:'var(--viz-series-1)'}))
    element('line',{x1:X(index),x2:X(index),y1:top,y2:bottom,stroke:'currentColor','stroke-dasharray':'3 3'})
    element('circle',{cx:X(index),cy:Y(series[index]),r:5,fill:'var(--viz-series-2)',stroke:'var(--fg)'})
  }
  svg.onclick = event => {
    const bounds = svg.getBoundingClientRect()
    const f = Math.min(1, Math.max(0,(event.clientX-bounds.left-65)/(bounds.width-84)))
    cursor[horizontal] = Math.round(f*(axes[horizontal].values.length-1))
    render()
  }
  render()
  new ResizeObserver(render).observe(svg)
}
