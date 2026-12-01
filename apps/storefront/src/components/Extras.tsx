import {useEffect,useState} from 'react';import type {Product} from '../types';import {useProducts,inr} from '../api';import {useStore} from '../store';import ProductCard from './ProductCard'
export default function Extras({p}:{p:Product}){
const all=useProducts(),{add,pushRecent,recent,boards,active,upd}=useStore(),[c,setC]=useState<{products:Product[];why:string}|null>(null),[err,setErr]=useState(false)
useEffect(()=>{pushRecent(p.id);setC(null);setErr(false);fetch('/api/complete/'+p.id).then(r=>r.json()).then(setC).catch(()=>setErr(true))},[p.id])
const rec=recent.filter(i=>i!==p.id).map(i=>all.find(x=>x.id===i)).filter(Boolean) as Product[]
const b=boards.find(x=>x.id===active)
return <>
<section className="mt-20"><h2 className="font-serif text-3xl">Complete the look</h2>
{err&&<p className="mt-3 text-sm">Couldn't load suggestions.</p>}{!c&&!err&&<p className="mt-3 text-sm">Loading…</p>}
{c&&<><p className="mt-2 text-sm text-cocoa/70 max-w-lg">{c.why}</p><div className="mt-4 grid grid-cols-2 md:grid-cols-4 gap-5 items-start">{[p,...c.products].map((x,i)=><ProductCard key={x.id} p={x} i={i}/>)}</div>
<button className="btn mt-6" onClick={()=>[p,...c.products].forEach(x=>x.stock>0&&add(x.id))}>Add all to bag · {inr([p,...c.products].reduce((a,x)=>a+x.price,0))}</button></>}
{b&&<button className="btn2 mt-6 ml-3" onClick={()=>upd(x=>x.items.includes(p.id)?x:{...x,items:[...x.items,p.id]})}>＋ Add to moodboard “{b.name}”</button>}</section>
{!!rec.length&&<section className="mt-20"><h2 className="font-serif text-3xl mb-6">Recently viewed</h2><div className="grid grid-cols-2 md:grid-cols-4 gap-5">{rec.slice(0,4).map((x,i)=><ProductCard key={x.id} p={x} i={i}/>)}</div></section>}</>}
