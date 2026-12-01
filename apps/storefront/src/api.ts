import {useEffect,useState} from 'react'
import type {Product} from './types'
let cache:Promise<Product[]>|null=null
export const getProducts=()=>(cache??=fetch('/api/products').then(r=>r.json()))
export const useProducts=()=>{const[p,setP]=useState<Product[]>([]);useEffect(()=>{getProducts().then(setP)},[]);return p}
export const chat=(message:string,state:object)=>fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message,state})}).then(r=>r.json())
export const inr=(n:number)=>'₹'+n.toLocaleString('en-IN')
