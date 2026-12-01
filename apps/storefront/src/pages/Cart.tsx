import {useState} from 'react';import {Link} from 'react-router-dom';import {useProducts,inr} from '../api';import {useStore} from '../store';import ProductCard from '../components/ProductCard'
export function Cart(){
const all=useProducts(),{cart,setQty}=useStore(),[msg,setMsg]=useState(false)
const lines=Object.entries(cart).map(([id,q])=>({p:all.find(x=>x.id===id),q})).filter(l=>l.p),sub=lines.reduce((a,l)=>a+l.p!.price*l.q,0)
return <div className="mx-auto max-w-4xl px-4 pt-12"><h1 className="font-serif text-5xl">Your bag</h1>
{!lines.length?<p className="mt-8">Your bag is empty. <Link to="/shop" className="underline">Browse the shop</Link></p>:<>
<div className="mt-8 divide-y divide-cocoa/15">{lines.map(({p,q})=><div key={p!.id} className="flex items-center gap-4 py-4"><img src={p!.images[0]} alt="" className="oval w-20 h-20 object-cover"/>
<Link to={`/product/${p!.id}`} className="flex-1"><p className="font-serif text-lg">{p!.name}</p><p className="text-sm text-cocoa/60">{p!.colour} · {inr(p!.price)}</p></Link>
<div className="rounded-full border border-cocoa/30"><button className="px-3 py-1" onClick={()=>setQty(p!.id,q-1)}>−</button>{q}<button className="px-3 py-1" onClick={()=>setQty(p!.id,q+1)}>+</button></div>
<p className="w-24 text-right">{inr(p!.price*q)}</p><button aria-label="Remove" onClick={()=>setQty(p!.id,0)}>✕</button></div>)}</div>
<div className="mt-6 text-right"><p>Subtotal {inr(sub)}</p><p className="font-serif text-3xl mt-1">Total {inr(sub)}</p><button className="btn mt-4" onClick={()=>setMsg(true)}>Checkout</button>
{msg&&<p className="mt-3 text-sm text-cocoa/70">This is a demo store, so checkout is disabled and nothing can be purchased.</p>}</div></>}</div>}
export function Wishlist(){
const all=useProducts(),wish=useStore(s=>s.wish),l=all.filter(p=>wish.includes(p.id))
return <div className="mx-auto max-w-6xl px-4 pt-12"><h1 className="font-serif text-5xl">Wishlist</h1>
{l.length?<div className="mt-8 grid grid-cols-2 md:grid-cols-4 gap-5">{l.map((p,i)=><ProductCard key={p.id} p={p} i={i}/>)}</div>:<p className="mt-8">Nothing saved yet. <Link to="/shop" className="underline">Browse the shop</Link></p>}</div>}
