// Pure scenario model shared with the offline reader. All prices are illustrative.
// Monetary results are estimates. Round for presentation only.
export function computePlan(s) {
  const check=(v,key,min=0,max=1e15,whole=false)=>{
    if(!Number.isFinite(v)||v<min||v>max||(whole&&!Number.isSafeInteger(v)))throw Error(key)
    return v
  }
  const ceil=x=>Math.ceil(x-Number.EPSILON*Math.abs(x)*2)
  const floor=x=>Math.floor(x+Number.EPSILON*Math.abs(x)*2)
  for(const key of ['tasks','days','batch','gpus','term','period'])check(s[key],key,1,1e9,true)
  check(s.installed,'installed',0,1e9,true)
  check(s.days,'days',1,31,true)
  check(s.term,'term',1,600,true)
  check(s.spare,'spare',0,1e6,true)
  check(s.hours,'hours',0.001,24)
  for(const key of ['load','availability'])check(s[key],key,0.0001,100)
  for(const key of ['seconds','usable','required','p95','slo'])check(s[key],key,0.000001)
  for(const key of ['apiFixed','peak','buy','busyW','idleW','priceKwh','nodeFixed','shared','rentHour','rentHours'])check(s[key],key)
  for(const key of ['memGrowth','timeGrowth','tailGrowth','demandGrowth'])check(s[key],key,-99,10000)
  check(s.attempts,'attempts',1)
  check(s.acceptedPct,'acceptedPct',0,100)
  check(s.pue,'pue',1)
  check(s.resale,'resale',0,s.buy)
  check(s.idleW,'idleW',0,s.busyW)
  const tasks=s.tasks*s.days,accepted=tasks*s.acceptedPct/100
  if(!Array.isArray(s.meters)||!s.meters.length)throw Error('meters')
  const meters=s.meters.map(m=>{
    const qty=check(m.qty,'qty'), unit=check(m.unit,'unit',0.000001), rate=check(m.rate,'rate')
    const step=check(m.step??0,'step'), calls=check(m.calls??s.attempts,'calls')
    const billable=step?ceil(qty/step)*step:qty
    const units=Math.max(0,tasks*calls*billable-check(m.free??0,'free'))
    return {name:m.name,units,cost:units*rate/unit}
  })
  const total=meters.reduce((a,b)=>a+b.cost,s.apiFixed)
  const cost=(sum)=>({total:sum,perTask:sum/tasks,perAccepted:accepted?sum/accepted:null})
  const api={...cost(total),meters}
  const hours=s.hours*s.days,eff=s.availability*s.load/10000
  const timeline=[]
  for(let month=0;month<s.term;month+=s.period){
    const grow=(v,pct)=>v*(1+pct/100)**(month/s.period)
    const seconds=grow(s.seconds,s.timeGrowth),required=grow(s.required,s.memGrowth)
    const tail=grow(s.p95,s.tailGrowth),daily=grow(s.tasks,s.demandGrowth),peak=grow(s.peak,s.demandGrowth)
    const cap=floor(s.hours*3600*eff/seconds)*s.batch
    const capHour=3600*eff*s.batch/seconds
    const dayNodes=cap?ceil(daily*s.attempts/cap):null
    const peakNodes=ceil(peak*s.attempts/capHour)
    const limits=[]
    if(required>s.usable)limits.push('memory')
    if(tail>s.slo)limits.push('latency')
    if(!cap)limits.push('window')
    const needed=limits.length?null:Math.max(dayNodes,peakNodes)+s.spare
    if(![required,seconds,tail,daily,peak,cap,peakNodes].every(Number.isFinite))throw Error('projection')
    timeline.push({month,seconds,required,tail,daily,cap,capHour,dayNodes,peakNodes,needed,limits,
      scale:needed!==null&&needed>s.installed,perNode:limits.length?null:floor(cap/s.attempts)})
  }
  const now=timeline[0]
  const technicalAt=timeline.find(t=>t.limits.length)?.month??null
  const expandAt=timeline.find(t=>t.scale)?.month??null
  const report={currency:s.currency,tasks,accepted,api,timeline,technicalAt,expandAt,
    perNode:now.perNode,needed:now.needed,gpus:now.needed===null?null:now.needed*s.gpus,
    local:null,rental:null}
  if(!Number.isFinite(total))throw Error('api')
  if(technicalAt===0)return report
  const n=now.needed
  const months=technicalAt??s.term
  const active=ceil(s.tasks*s.attempts/s.batch)*s.seconds*s.days/3600
  const powered=n*hours
  const energy=(active*s.busyW+Math.max(0,powered-active)*s.idleW)*s.pue/1000
  const electric=energy*s.priceKwh
  const capital=n*(s.buy-s.resale)/months
  const overhead=n*s.nodeFixed+s.shared
  const localTotal=capital+electric+overhead
  if(!Number.isFinite(localTotal))throw Error('local')
  report.local={...cost(localTotal),months,capital,active,powered,energy,electric,overhead,purchase:n*s.buy}
  // Rental quote is all-in per machine hour, including power and host maintenance.
  // Same reserved daily window, pre-warmed capacity and shared monthly services.
  if(s.rentHours>=hours&&s.rentHours<=24*s.days)
    report.rental=cost(n*s.rentHour*s.rentHours+s.shared)
  return report
}
