// The graph and the readout share the same Python-generated grid.
for (const section of document.querySelectorAll('.sweep')) {
  const data = JSON.parse(section.querySelector('script').textContent)
  const select = s => section.querySelector(s)
  const svg = select('svg.graph')
  const key = document.body.dataset.day + '-' + section.closest('.lab').id.slice(4)
  const diagram = document.createElement('div')
  svg.before(diagram)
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
    diagram.innerHTML = geometry(key, values[0], values[1], series[index], data.ledger?.[y][x])
    if (data.ledger) {
      const t = data.ledger[y][x]
      select('.ledger').textContent = '1,000 slots · '+t.bits_per_RE+' bit/RE · '+t.retries+' retries. Efficiency '+numeric(t.bytes_per_RB)+' bytes per RB-slot.'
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

// Draw the same selection as the Python grid, even when the plot axes swap.
function geometry(key, x, y, result, ledger) {
  const blue='var(--links)', red='var(--ochre)', ink='currentColor', soft='var(--quiet)'
  const rad=Math.PI/180, fmt=v=>Number(v.toFixed(3))
  const polar=(r,a)=>[r*Math.cos(a),r*Math.sin(a)]
  const lines=[]
  let title
  function text(x,y,t,c=ink,at='middle') {
    lines.push(`<text fill="${c}" x="${x}" y="${y}" text-anchor="${at}">${t}</text>`)
  }
  function line(x,y,u,v,c=soft,w=1,dash='none') {
    lines.push(`<line x1="${x}" y1="${y}" x2="${u}" y2="${v}" stroke="${c}" stroke-width="${w}" stroke-dasharray="${dash}"/>`)
  }
  function circle(x,y,r,c,inside='none') {
    lines.push(`<circle cx="${x}" cy="${y}" r="${r}" stroke="${c}" stroke-width="1.4" fill="${inside}"/>`)
  }
  function box(x,y,w,h,c,opacity=.12) {
    lines.push(`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}" fill-opacity="${opacity}" stroke="${c}"/>`)
  }
  function vector(a,b,x,y,c) {
    const u=a+x,v=b-y,d=Math.atan2(-y,x)
    if (Math.hypot(x,y)<5) return circle(u,v,2.5,c,c)
    line(a,b,u,v,c,2.6)
    for (const q of [d+.5,d-.5]) line(u,v,u-7*Math.cos(q),v-7*Math.sin(q),c,2.5)
  }
  function legend(a,b,c) {
    text(181,57,a,blue,'start')
    text(181,88,b,red,'start')
    text(181,119,c,ink,'start')
  }
  if (key==='9-1') {
    const a=x*rad,q=Math.sin(a)+y*Math.cos(a)
    line(10,85,161,85)
    line(85,10,85,160)
    text(160,105,'I',soft)
    text(70,18,'Q',soft)
    circle(85,85,29*Math.hypot(1,y),soft)
    vector(85,85,29,29*y,blue)
    vector(85,85,29*result,29*q,red)
    legend(`Start (1, ${y})`,`I′ = ${fmt(result)}`,`Q′ = ${fmt(q)}`)
    title=`Rotated sample (${fmt(result)}, ${fmt(q)}) at ${x} degrees`
  } else if (key==='12-2') {
    const pos=a=>164+24*a
    line(pos(-6),89,pos(8),89)
    for (const k of [-2,0,2]) line(pos(k),54,pos(k),113,soft,1,'4 3')
    for (const k of [-3,-1,1,3]) {
      circle(pos(k),89,4,blue,blue)
      text(pos(k),132,k)
    }
    circle(pos(result),89,10,blue)
    line(pos(x+y),57,pos(x+y),88,red,2)
    circle(pos(x+y),57,4,red,red)
    text(180,26,`Received I = ${fmt(x+y)}`,red)
    text(180,158,`Sent ${y}     ·     Nearest level ${result}`,blue)
    title=`Received ${fmt(x+y)}, nearest I level ${result}, dashed lines mark decision boundaries`
  } else if (key==='17-2') {
    const [u,v]=polar(y,x*rad)
    line(17,146,161,146)
    line(17,146,17,4)
    box(17,103,43,43,red)
    vector(17,146,43*u,43*v,blue)
    vector(17,146,43*Math.min(1,u),43*Math.min(1,v),red)
    legend(`Input ${x}°`,`After ${fmt(x+result)}°`,'Limits I, Q ≤ 1')
    title=`Clipped angle ${fmt(x+result)} degrees for an input angle of ${x} degrees`
  } else if (key==='19-1' || key==='23-1') {
    const two=key==='19-1'
    const [a,b]=two ? polar(1,2*Math.PI*2*x/32) : [1,0]
    const [u,v]=two ? polar(1,2*Math.PI*y*x/32) : polar(y,x*rad)
    for (const cx of [85,273]) {
      line(cx-69,80,cx+69,80,soft,1,'3 4')
      line(cx,11,cx,149,soft,1,'3 4')
    }
    vector(85,80,33*a,33*b,blue)
    vector(85+33*a,80-33*b,33*u,33*v,red)
    vector(273,80,33*(a+u),33*(b+v),ink)
    text(85,166,two?'Two tones':'Direct + echo')
    text(273,166,`Length ${fmt(Math.hypot(a+u,b+v))}`)
    title=`Sum of the two arrows has length ${fmt(Math.hypot(a+u,b+v))}`
  } else if (key==='20-1') {
    text(180,24,'Direct path in the FFT window')
    for (let i=0;i<16;i++) {
      const xp=5+i*22
      const prev=i-x < -y, source=(16+i-x)%16
      for (const row of [0,1]) {
        const color=row && i<x ? red : blue
        box(xp,36+74*row,20,28,color)
        text(xp+10,55+74*row,row ? (prev?'×':source) : i,color)
      }
    }
    text(180,98,`Echo delayed by ${x} sample${x===1?'':'s'}`)
    text(180,163,x>y?'× comes from the previous symbol':'All samples belong to this symbol',x>y?red:blue)
    const count=Math.max(0,x-y)
    if (!count) title=`The echo starts at sample ${result}. All 16 samples belong to the current symbol.`
    else if (count===1) title='Only the first sample of the echo comes from the previous symbol.'
    else title=`The first ${count} samples of the echo come from the previous symbol.`
  } else if (key==='28-1') {
    const q=Math.sqrt(1-x*x)
    line(18,142,148,142)
    line(18,142,18,11)
    vector(18,142,113,0,blue)
    vector(18,142,113*x,113*q,red)
    line(131,142,18+113*x,142-113*q,soft,1.4,'4 4')
    legend('Unit column A','Unit column B',`Angle ${fmt(Math.acos(x)/rad)}°`)
    title=`Real unit columns with correlation ${x} and separation ${fmt(Math.acos(x)/rad)} degrees`
  } else if (key==='40-3') {
    const entries=[['Delivered',ledger.delivered,blue],['Waiting',ledger.waiting,red],
      ['Discarded',ledger.discarded,ink],['In flight',ledger.in_flight,soft]]
    let left=6
    for (const [i,[label,count,c]] of entries.entries()) {
      const width=348*count/(1000*y)
      if (width) box(left,42,width,34,c,.48)
      left+=width
      const a=8+180*(i%2), b=102+42*Math.floor(i/2)
      text(a,b,label,c,'start')
      text(a,b+19,count.toLocaleString('en-US'),c,'start')
    }
    title=`${(1000*y).toLocaleString('en-US')} bytes admitted`
    text(180,26,title)
  } else return ''
  return `<svg viewBox="0 0 360 175" class="geometry" role="img" aria-label="${title}" stroke-linecap="round">${lines.join('')}</svg>`
}
