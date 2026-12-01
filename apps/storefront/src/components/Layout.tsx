import {Link,Outlet,useNavigate} from 'react-router-dom';import {useStore} from '../store';import Muse from './Muse'
export default function Layout(){
const n=useNavigate();const cart=useStore(s=>Object.values(s.cart).reduce((a,b)=>a+b,0));const wish=useStore(s=>s.wish.length)
return <>
<div className="bg-cocoa text-cream/80 text-xs text-center py-2">Demo store · Morrow & Muse is fictional · products are not for sale</div>
<header className="sticky top-0 z-30 px-3 pt-3"><nav className="mx-auto max-w-6xl flex items-center gap-3 rounded-full bg-cocoa text-cream px-5 py-3">
<Link to="/" className="font-serif text-xl">Morrow & Muse</Link>{[["Shop","/shop"],["Muse Studio","/studio"],["Moodboards","/moodboards"],["Style quiz","/quiz"]].map(([t,u])=><Link key={u} to={u} className="hidden md:block ml-3 hover:text-powder">{t}</Link>)}
<form className="ml-auto flex-1 max-w-[200px]" onSubmit={e=>{e.preventDefault();n('/shop?q='+encodeURIComponent(String(new FormData(e.currentTarget).get('q'))))}}><input name="q" placeholder="Search" className="w-full rounded-full bg-cream/10 px-4 py-1.5 text-sm placeholder:text-cream/60 outline-none"/></form>
<Link to="/wishlist" className="hover:text-powder">♡ {wish}</Link><Link to="/cart" className="hover:text-powder">Bag {cart}</Link></nav></header>
<div className="md:hidden flex gap-4 overflow-x-auto px-4 py-2 text-sm">{[["Shop","/shop"],["Muse Studio","/studio"],["Moodboards","/moodboards"],["Style quiz","/quiz"]].map(([t,u])=><Link key={u} to={u} className="shrink-0 underline-offset-4 hover:underline">{t}</Link>)}</div>
<main className="min-h-[70vh]"><Outlet/></main>
<footer className="mt-24 bg-cocoa text-cream/80"><div className="mx-auto max-w-6xl px-4 py-12 grid sm:grid-cols-3 gap-8 text-sm"><div><p className="font-serif text-2xl text-cream">Morrow & Muse</p><p className="mt-2">Make a home that feels like you.</p></div>
<div className="flex flex-col gap-1"><Link to="/shop">Shop all</Link><Link to="/wishlist">Wishlist</Link><Link to="/cart">Bag</Link></div><p>A fictional demo brand built to showcase storefront and AI shopping-assistant development. Nothing here is for sale.</p></div></footer>
<Muse/></>}
