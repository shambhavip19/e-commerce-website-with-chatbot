import {useEffect,useState} from 'react';import {useSearchParams} from 'react-router-dom';import {useProducts,inr} from '../api';import ProductCard from '../components/ProductCard'
export default function Shop(){
const all=useProducts(),[sp,setSp]=useSearchParams(),q=(sp.get('q')||'').toLowerCase(),cat=sp.get('category')||'',coll=sp.get('collection')||''
const[max,setMax]=useState(7000),[col,setCol]=useState(''),[stock,setStock]=useState(false),[sort,setSort]=useState('')
const[cm,setCm]=useState<Record<string,{id:string}[]>>({});useEffect(()=>{fetch('/api/collections').then(r=>r.json()).then(setCm)},[])
const cats=[...new Set(all.map(p=>p.category))],cols=[...new Map(all.map(p=>[p.colour,p.colour_hex]))]
let r=all.filter(p=>(!cat||p.category===cat)&&(!coll||(cm[coll]||[]).some(x=>x.id===p.id))&&p.price<=max&&(!col||p.colour===col)&&(!stock||p.stock>0)&&(!q||(p.name+p.description+p.material+p.category+p.styles.join(' ')).toLowerCase().includes(q)))
if(sort)r=[...r].sort((a,b)=>sort==='lo'?a.price-b.price:b.price-a.price)
const setCat=(c:string)=>{const n=new URLSearchParams(sp);c?n.set('category',c):n.delete('category');setSp(n)}
return <div className="mx-auto max-w-6xl px-4 pt-12"><h1 className="font-serif text-5xl">{coll||cat||'All pieces'}{q&&<span className="text-cocoa/50"> · “{q}”</span>}</h1>
<div className="mt-6 flex flex-wrap gap-2">{['',...cats].map(c=><button key={c} onClick={()=>setCat(c)} className={`rounded-full px-4 py-1.5 text-sm border border-cocoa/30 ${cat===c?'bg-powder':''}`}>{c||'All'}</button>)}</div>
<div className="mt-5 flex flex-wrap items-center gap-x-6 gap-y-3 text-sm">
<label>Up to {inr(max)} <input type="range" min={300} max={7000} step={100} value={max} onChange={e=>setMax(+e.target.value)} className="align-middle accent-[#49372F]"/></label>
<div className="flex gap-1.5">{cols.map(([n,h])=><button key={n} title={n} aria-label={n} onClick={()=>setCol(col===n?'':n)} style={{background:h}} className={`w-6 h-6 rounded-full border ${col===n?'ring-2 ring-cocoa ring-offset-2 ring-offset-cream':'border-cocoa/20'}`}/>)}</div>
<label><input type="checkbox" checked={stock} onChange={e=>setStock(e.target.checked)}/> In stock only</label>
<select value={sort} onChange={e=>setSort(e.target.value)} className="ml-auto rounded-full border border-cocoa/30 bg-transparent px-3 py-1.5"><option value="">Featured</option><option value="lo">Price: low to high</option><option value="hi">Price: high to low</option></select></div>
<p className="mt-4 text-sm text-cocoa/60">{r.length} pieces</p>
{!all.length?<p className="mt-12">Loading…</p>:r.length?<div className="mt-6 grid grid-cols-2 md:grid-cols-4 gap-5">{r.map((p,i)=><ProductCard key={p.id} p={p} i={i}/>)}</div>:<p className="mt-12">No pieces match these filters.</p>}</div>}
