import {useState} from 'react';import {Link,useParams} from 'react-router-dom';import {useProducts,inr} from '../api';import {useStore} from '../store';import Extras from '../components/Extras';import ProductCard from '../components/ProductCard'
export default function ProductPage(){
const{id}=useParams(),all=useProducts(),{add,wish,toggle}=useStore(),[im,setIm]=useState(0),[q,setQ]=useState(1),[ok,setOk]=useState(false)
const p=all.find(x=>x.id===id);if(!p)return <p className="p-12">Loading…</p>
const sib=all.filter(x=>x.name===p.name),rel=all.filter(x=>x.category===p.category&&x.name!==p.name).slice(0,4)
return <div className="mx-auto max-w-6xl px-4 pt-12"><div className="grid md:grid-cols-2 gap-12">
<div className="flex gap-4"><div className="flex flex-col gap-3">{p.images.map((s,i)=><button key={s} onClick={()=>setIm(i)} className={`w-16 h-20 overflow-hidden oval ${im===i?'ring-2 ring-cocoa':''}`}><img src={s} alt="" className="w-full h-full object-cover"/></button>)}</div>
<img src={p.images[im]} alt={p.name} className="arch flex-1 min-w-0 aspect-[4/5] object-cover"/></div>
<div className="self-center"><p className="text-xs tracking-[.3em] uppercase text-cocoa/60">{p.category}</p><h1 className="font-serif text-5xl mt-2">{p.name}</h1><p className="text-2xl mt-3">{inr(p.price)}</p><p className="mt-5 max-w-md">{p.description}</p>
<p className="mt-4 text-sm text-cocoa/70">Material: {p.material} · Style: {p.styles.join(', ')} · Rooms: {p.rooms.join(', ')}</p>
<p className="mt-5 text-sm">Colour: {p.colour}</p><div className="flex gap-2 mt-2">{sib.map(s=><Link key={s.id} to={`/product/${s.id}`} title={s.colour} style={{background:s.colour_hex}} className={`w-8 h-8 rounded-full border ${s.id===p.id?'ring-2 ring-cocoa ring-offset-2 ring-offset-cream':'border-cocoa/20'}`}/>)}</div>
<div className="mt-7 flex flex-wrap items-center gap-3"><div className="rounded-full border border-cocoa/30 flex items-center"><button className="px-4 py-2" onClick={()=>setQ(Math.max(1,q-1))}>−</button><span>{q}</span><button className="px-4 py-2" onClick={()=>setQ(q+1)}>+</button></div>
<button disabled={p.stock<=0} onClick={()=>{add(p.id,q);setOk(true);setTimeout(()=>setOk(false),1500)}} className="btn disabled:opacity-40">{p.stock<=0?'Sold out':ok?'Added ✓':'Add to bag'}</button>
<button onClick={()=>toggle(p.id)} className="btn2">{wish.includes(p.id)?'♥ Saved':'♡ Wishlist'}</button></div>
<p className="mt-4 text-xs text-cocoa/60">{p.stock>0?`${p.stock} in stock (demo data)`:'Currently unavailable'} · Fictional product, not for sale.</p></div></div>
<Extras p={p}/><h2 className="font-serif text-3xl mt-24 mb-6">You may also like</h2><div className="grid grid-cols-2 md:grid-cols-4 gap-5">{rel.map((x,i)=><ProductCard key={x.id} p={x} i={i}/>)}</div></div>}
