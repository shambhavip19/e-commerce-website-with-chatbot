import {Link} from 'react-router-dom';import type {Product} from '../types';import {inr} from '../api';import {useStore} from '../store'
export default function ProductCard({p,i=0}:{p:Product;i?:number}){
const{wish,toggle}=useStore();const w=wish.includes(p.id)
return <div className={`group rise ${i%2?'sm:mt-10':''}`}>
<div className={`relative overflow-hidden bg-powder/40 aspect-[4/5] ${i%2?'blob':'arch'}`}>
<Link to={`/product/${p.id}`}><img src={p.images[0]} alt={p.name} className="absolute inset-0 w-full h-full object-cover"/><img src={p.images[1]} alt="" className="absolute inset-0 w-full h-full object-cover opacity-0 transition duration-500 group-hover:opacity-100"/></Link>
<button aria-label="Wishlist" onClick={()=>toggle(p.id)} className="absolute top-4 right-4 rounded-full bg-cream/90 w-9 h-9">{w?'♥':'♡'}</button>
{p.stock<=0&&<span className="absolute bottom-4 left-1/2 -translate-x-1/2 rounded-full bg-cocoa text-cream text-xs px-3 py-1">Sold out</span>}</div>
<Link to={`/product/${p.id}`} className="block mt-3 text-center"><p className="font-serif text-lg leading-tight">{p.name}</p><p className="text-sm text-cocoa/70">{p.colour} · {inr(p.price)}</p></Link></div>}
