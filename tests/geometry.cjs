const fs=require("fs"),vm=require('vm'),assert=require('assert/strict')
const ctx={document:{querySelectorAll:()=>[]}}
vm.runInNewContext(fs.readFileSync("docs/sweeps.js","utf8"),ctx)
let n=0
for (const key of ['9-1','12-2','17-2','19-1','20-1','23-1','28-1','40-3']) {
 const [ch,lab]=key.split('-')
 const doc=fs.readFileSync("docs/day-"+ch.padStart(2,'0')+".html","utf8")
 const d=JSON.parse([...doc.matchAll(/<script type="application\/json">(.*?)<\/script>/g)][lab-1][1])
 for(const [ix,x] of d.x.values.entries())for(const [iy,y] of d.y.values.entries()){
    const val=d.rows[iy][ix], t=d.ledger?.[iy][ix]
    const s=ctx.geometry(key,x,y,val,t)
    assert(s&&!/NaN|undefined|Infinity/.test(s),key+x+y)
    if(key==='9-1') assert(Math.abs(Math.cos(x*Math.PI/180)-y*Math.sin(x*Math.PI/180)-val)<1e-6)
    if(key==='12-2') assert.equal([-3,-1,1,3].sort((a,b)=>Math.abs(x+y-a)-Math.abs(x+y-b))[0],val)
    if(key==='17-2') assert(Math.abs(Math.atan2(Math.min(1,y*Math.sin(x*Math.PI/180)),Math.min(1,y*Math.cos(x*Math.PI/180)))*180/Math.PI-x-val)<1e-6)
    if (['19-1','23-1'].includes(key)){
      let mag=Number(s.match(/Length ([0-9.]+)</)[1])
      assert(Math.abs(mag-(key==='19-1'?Math.sqrt(val):10**(val/20)))<0.00051)
    }
    if(key==='20-1'){
      assert.equal((s.match(/>×<\/text>/g)||[]).length,Math.max(0,x-y))
      assert.equal(val,x>y?-1:(16-x)%16)
      if (x<=y) assert(s.includes(`echo starts at sample ${val}.`))
      else if (x===y+1) assert(s.includes('Only the first sample of the echo'))
      else assert(s.includes(`first ${x-y} samples of the echo`))
    }
    if(key==='28-1')assert(Math.abs(val-y-10*Math.log10((1-Math.cos(Math.acos(x)))/2))<1e-6)
    if(key==='40-3') {
      assert.equal(t.delivered+t.waiting+t.discarded+t.in_flight,y*1000)
      assert(Math.abs(t.delivered*8/1e6-val)<1e-6)
    }
    n++
 }
}
console.log(n,"live figure states verified")
