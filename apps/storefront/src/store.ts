import {create} from 'zustand';import {persist} from 'zustand/middleware'
export type Board={id:string;name:string;items:string[];swatches:string[];images:string[]}
type S={cart:Record<string,number>;wish:string[];recent:string[];boards:Board[];active:string;
add:(id:string,n?:number)=>void;setQty:(id:string,q:number)=>void;toggle:(id:string)=>void;pushRecent:(id:string)=>void;
newBoard:(name:string,items?:string[])=>void;delBoard:(id:string)=>void;setActive:(id:string)=>void;upd:(f:(b:Board)=>Board)=>void}
export const useStore=create<S>()(persist(set=>({cart:{},wish:[],recent:[],boards:[{id:'b1',name:'My first board',items:[],swatches:[],images:[]}],active:'b1',
add:(id,n=1)=>set(s=>({cart:{...s.cart,[id]:(s.cart[id]||0)+n}})),
setQty:(id,q)=>set(s=>{const c={...s.cart};if(q>0)c[id]=q;else delete c[id];return{cart:c}}),
toggle:id=>set(s=>({wish:s.wish.includes(id)?s.wish.filter(x=>x!==id):[...s.wish,id]})),
pushRecent:id=>set(s=>({recent:[id,...s.recent.filter(x=>x!==id)].slice(0,8)})),
newBoard:(name,items=[])=>set(s=>{const id='b'+Date.now();return{boards:[...s.boards,{id,name,items,swatches:[],images:[]}],active:id}}),
delBoard:id=>set(s=>{const b=s.boards.filter(x=>x.id!==id);return{boards:b,active:b[0]?.id??''}}),
setActive:id=>set({active:id}),
upd:f=>set(s=>({boards:s.boards.map(b=>b.id===s.active?f(b):b)}))}),{name:'mm-store'}))
