import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {computePlan} from './plan.mjs'
const source=JSON.parse(readFileSync(new URL('./example.json',import.meta.url),'utf8'))
const plan=patch=>computePlan({...source,...patch})
const equal=(a,b)=>assert.ok(Math.abs(a-b)<1e-8, String(a)+' vs '+b)
test('split rates use the right units and accepted denominator',()=>{
 const r=plan()
 equal(r.api.total,16372.8)
 equal(r.api.perAccepted,0.4548)
 assert.deepEqual(r.api.meters.map(x=>x.units),[43200000,10800000,270000])
})
test('round each event, apply a free pool once, keep a fixed fee',()=>{
 const r=plan({tasks:10,days:1,apiFixed:5,meters:[{name:'seconds',qty:61,step:60,unit:60,rate:0.4,free:120,calls:1}]})
 equal(r.api.total,12.2)
})
test('independent routes use the given calls per parent task',()=>{
 const r=plan({tasks:1000,days:1,meters:[[1,.001],[1,.002],[.9,.01],[.1,.04],[1,.004]].map(([calls,rate])=>({qty:1,unit:1,calls,rate}))})
 equal(r.api.total,20)
})
test('peak and daily capacity differ, no double counting hosts or parallelism',()=>{
 const r=plan()
 assert.deepEqual([r.timeline[0].cap,r.perNode,r.timeline[0].dayNodes,r.needed,r.expandAt],[912,760,2,4,0])
 assert.deepEqual([r.local.active,r.local.powered,r.local.energy,r.local.electric],[900,2400,1068.75,855])
 assert.deepEqual([r.local.total,r.local.capital,r.rental.total],[18455,16000,29400])
 assert.deepEqual([plan({peak:0}).needed,plan({gpus:4}).gpus,plan({batch:2}).needed,plan({spare:1}).needed],[2,16,2,5])
})
test('support window depends on the first constraint of the deployed configuration',()=>{
 const r=plan()
 assert.equal(r.technicalAt,12)
 assert.deepEqual(r.timeline[2].limits,['memory'])
 const slow=plan({memGrowth:10,tailGrowth:10})
 assert.equal(slow.technicalAt,null)
 assert.equal(slow.local.total,10455)
 assert.equal(plan({memGrowth:0,tailGrowth:30}).technicalAt,12)
 assert.equal(plan({installed:6,memGrowth:0,tailGrowth:0}).expandAt,18)
})
test('failure now and zero acceptance do not create fictitious prices',()=>{
 for(const p of [{required:41},{p95:121},{seconds:86400}]){
  const r=plan(p)
  assert.equal(r.technicalAt,0)
  assert.equal(r.local,null)
  assert.equal(r.needed,null)
  assert.ok(r.api.total>0)
 }
 const r=plan({acceptedPct:0,rentHours:100})
 assert.equal(r.local.perAccepted,null)
 assert.equal(r.api.perAccepted,null)
 assert.equal(r.rental,null)
})
test('invalid capacity or costs rejected',()=>{
 for(const p of [{load:0},{batch:0},{attempts:0.99},{resale:70000},{idleW:1100},{days:32},{period:0},{meters:[]},{acceptedPct:110}])assert.throws(()=>plan(p))
})
