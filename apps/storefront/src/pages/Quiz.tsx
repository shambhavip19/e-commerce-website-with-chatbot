import {useEffect,useState} from 'react';import {Link} from 'react-router-dom';import type {Product} from '../types';import ProductCard from '../components/ProductCard'
type Q={q:string;options:string[]};type R={profile:{name:string;desc:string;styles:string[];colours:string[]};products:Product[];collection:string}
export default function Quiz(){
const[qs,setQs]=useState<Q[]>([]),[a,setA]=useState<number[]>([]),[r,setR]=useState<R|null>(null),[err,setErr]=useState(false),[bad,setBad]=useState(false)
useEffect(()=>{fetch('/api/quiz').then(x=>x.json()).then(setQs).catch(()=>setErr(true))},[])
async function pick(i:number){
const n=[...a,i];setA(n)
if(n.length===qs.length){setBad(false)
try{const x=await fetch('/api/quiz',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({answers:n})});if(!x.ok)throw 0;setR(await x.json())}catch{setBad(true)}}}
const retake=()=>{setA([]);setR(null);setBad(false)}
if(err)return <p className="p-12">Couldn't load the quiz. Is the API running?</p>
if(!qs.length)return <p className="p-12">Loading…</p>
if(r)return <div className="px-4 md:px-10 pt-12"><p className="text-xs tracking-[.3em] uppercase text-gold">Your style</p><h1 className="font-serif text-6xl md:text-8xl">{r.profile.name}</h1><p className="mt-4 max-w-lg text-lg">{r.profile.desc}</p>
<div className="mt-6 flex gap-3"><Link className="btn" to={`/shop?collection=${encodeURIComponent(r.collection)}`}>Shop {r.collection}</Link><button className="btn2" onClick={retake}>Retake</button></div>
<div className="mt-12 grid grid-cols-2 md:grid-cols-4 gap-5 items-start">{r.products.map((p,i)=><ProductCard key={p.id} p={p} i={i}/>)}</div></div>
if(a.length>=qs.length)return <div className="p-12"><p className="font-serif text-3xl">{bad?"Couldn't get your results. Is the API running?":"Finding your pieces…"}</p>{bad&&<button className="btn mt-4" onClick={retake}>Retake the quiz</button>}</div>
const q=qs[a.length]
return <div className="px-4 md:px-10 pt-12 min-h-[60vh]"><p className="text-xs tracking-[.3em] uppercase text-gold">Style quiz · {a.length+1} of {qs.length}</p><h1 className="font-serif text-5xl md:text-7xl mt-2 max-w-3xl">{q.q}</h1>
<div className="mt-10 grid sm:grid-cols-2 gap-4 max-w-3xl">{q.options.map((o,i)=><button key={o} onClick={()=>pick(i)} className="text-left rounded-[2rem] border border-cocoa/30 p-6 font-serif text-xl transition hover:bg-cocoa hover:text-cream">{o}</button>)}</div>
{!!a.length&&<button className="mt-6 text-sm underline" onClick={()=>setA(a.slice(0,-1))}>← Back</button>}</div>}