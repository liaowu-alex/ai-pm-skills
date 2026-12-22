import {readFileSync} from 'node:fs'
import {computePlan} from './plan.mjs'
if(!process.argv[2])throw Error('Usage: node run.mjs example.json')
console.log(JSON.stringify(computePlan(JSON.parse(readFileSync(process.argv[2],'utf8'))),null,2))
