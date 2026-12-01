import {useEffect,useRef,useState} from 'react';import {Link} from 'react-router-dom';import {chat,inr} from '../api';import type {Product} from '../types'
type Msg={role:'u'|'m';text:string;products?:Product[];pairs?:Product[]}
const Mini=({p}:{p:Product})=><Link to={`/product/${p.id}`} className="flex gap-3 items-center rounded-2xl bg-cream p-2 hover:bg-powder"><img src={p.images[0]} alt="" className="w-14 h-[70px] object-cover arch"/><div className="text-sm"><p className="font-serif">{p.name}</p><p className="text-cocoa/70">{p.colour} · {inr(p.price)}</p></div></Link>
export default function Muse(){
const[open,setOpen]=useState(false),[v,setV]=useState(''),[busy,setB]=useState(false),st=useRef({}),end=useRef<HTMLDivElement>(null)
const[m,setM]=useState<Msg[]>([{role:'m',text:"Hi, I'm Muse. Tell me about your space, budget and style, and I'll find pieces from our catalogue."}])
useEffect(()=>{const f=()=>setOpen(true);addEventListener('open-muse',f);return()=>removeEventListener('open-muse',f)},[])
useEffect(()=>{end.current?.scrollIntoView({behavior:'smooth'})},[m])
async function send(t:string){if(!t.trim()||busy)return;setM(x=>[...x,{role:'u',text:t}]);setV('');setB(true)
try{const r=await chat(t,st.current);st.current=r.state;setM(x=>[...x,{role:'m',text:r.reply,products:r.products,pairs:r.pairs}])}catch{setM(x=>[...x,{role:'m',text:"Sorry, I couldn't reach the catalogue right now."}])}setB(false)}
return <>
{!open&&<button onClick={()=>setOpen(true)} className="fixed bottom-5 right-5 z-40 btn shadow-lg">✦ Ask Muse</button>}
{open&&<div className="fixed z-40 bottom-0 right-0 sm:bottom-5 sm:right-5 w-full sm:w-[380px] h-[80vh] sm:h-[600px] flex flex-col bg-powder sm:rounded-[2rem] rounded-t-[2rem] shadow-2xl border border-cocoa/10 overflow-hidden">
<div className="bg-cocoa text-cream px-5 py-4 flex justify-between items-center"><div><p className="font-serif text-xl">Muse</p><p className="text-xs text-cream/70">Your personal home stylist</p></div><Link to="/studio" onClick={()=>setOpen(false)} className="text-xs underline ml-auto mr-3">Room stylist</Link><button onClick={()=>setOpen(false)} aria-label="Close">✕</button></div>
<div className="flex-1 overflow-y-auto p-4 space-y-3 bg-cream/80">
{m.map((x,i)=><div key={i} className={x.role==='u'?'text-right':''}><p className={`inline-block max-w-[90%] text-sm rounded-3xl px-4 py-2 text-left ${x.role==='u'?'bg-cocoa text-cream':'bg-white'}`}>{x.text}</p>
{!!x.products?.length&&<div className="mt-2 space-y-2">{x.products.map(p=><Mini key={p.id} p={p}/>)}</div>}
{!!x.pairs?.length&&<div className="mt-2"><p className="text-xs uppercase tracking-widest text-cocoa/60 mb-1">Pairs well with</p><div className="space-y-2">{x.pairs.map(p=><Mini key={p.id} p={p}/>)}</div></div>}</div>)}
{busy&&<p className="text-sm text-cocoa/60">Muse is browsing the catalogue…</p>}<div ref={end}/></div>
<div className="px-3 pt-2 flex gap-2 overflow-x-auto bg-cream/80">{['Housewarming gift under ₹1,500','Calm bedroom, japandi','Cheaper','Boho lighting'].map(c=><button key={c} onClick={()=>send(c)} className="shrink-0 rounded-full border border-cocoa/30 px-3 py-1 text-xs hover:bg-powder">{c}</button>)}</div>
<form onSubmit={e=>{e.preventDefault();send(v)}} className="p-3 flex gap-2 bg-cream/80"><input value={v} onChange={e=>setV(e.target.value)} placeholder="Describe what you need…" className="flex-1 rounded-full bg-white px-4 py-2 text-sm outline-none"/><button className="btn !px-4">Send</button></form></div>}</>}
