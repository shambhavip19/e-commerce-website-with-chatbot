"""Muse API: catalogue endpoints + grounded shopping assistant.
LLM (if ANTHROPIC_API_KEY set) only parses intent and phrases replies; products always come from the catalogue.
Swap load_catalogue() to ingest another business's feed."""
import json,os,re
from pathlib import Path
from fastapi import FastAPI,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
def load_catalogue():return json.loads((Path(__file__).parent/"data/catalogue.json").read_text())
P=load_catalogue();BY={p["id"]:p for p in P}
app=FastAPI(title="Muse API");app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_methods=["*"],allow_headers=["*"])
CATS=sorted({p["category"] for p in P});COLS=sorted({p["colour"] for p in P})
V,L,W,T,D,C="Vases & Planters","Lighting","Wall Art & Mirrors","Textiles","Tableware","Candles & Scent"
KW={"armchair":"Furniture","chair":"Furniture","furniture":"Furniture","vase":V,"planter":V,"plant":V,"flower":V,"lamp":L,"light":L,"pendant":L,"mirror":W,"art":W,"print":W,"poster":W,"cushion":T,"pillow":T,"throw":T,"blanket":T,"rug":T,"bowl":D,"mug":D,"plate":D,"candle":C,"diffuser":C,"fragrance":C,"scent":C}
COLW={"blue":"Sky Blue","sky":"Sky Blue","gold":"Golden","golden":"Golden","yellow":"Golden","brown":"Cocoa","cocoa":"Cocoa","white":"Ivory","cream":"Ivory","ivory":"Ivory","green":"Sage","sage":"Sage","beige":"Sand","sand":"Sand","orange":"Terracotta","terracotta":"Terracotta"}
STY=["minimal","boho","japandi","classic","modern"]
SYN={"elegant":["classic","minimal"],"subtle":["minimal"],"understated":["minimal"],"cosy":["boho"],"cozy":["boho"],"warm":["boho"],"calm":["japandi"],"natural":["japandi","boho"],"sleek":["modern"]}
ROOMS={"living":"living room","bedroom":"bedroom","dining":"dining","kitchen":"dining","study":"workspace","desk":"workspace","office":"workspace","workspace":"workspace","entryway":"entryway","entrance":"entryway","hallway":"entryway"}
OCC={"housewarming":"housewarming","gift":"gifting","present":"gifting","diwali":"festive","festive":"festive","festival":"festive"}
UNSUP=["sofa","couch","bed frame","wardrobe","curtain","dining table","bookshelf"]
COMP={"Furniture":[L,T],V:[C,T],L:[T,W],W:[L,V],T:[C,L],D:[C,V],C:[D,T]}

def llm(system,user,mx=500):
    if not os.getenv("ANTHROPIC_API_KEY"):raise RuntimeError("no key")
    import anthropic
    r=anthropic.Anthropic().messages.create(model=os.getenv("MUSE_MODEL","claude-sonnet-5-5"),max_tokens=mx,system=system,messages=[{"role":"user","content":user}])
    return r.content[0].text

def rules(m):
    t=m.lower();tk=re.findall(r"[a-z]+",t);ws=set(tk)|{w.rstrip("s") for w in tk};c={}
    b=re.search(r"(?:under|below|within|less than|up ?to|max|budget(?: of)?)\s*(?:₹|rs\.?|inr)?\s*([\d,]+)",t)
    if b:c["max_price"]=int(b[1].replace(",",""))
    c["cheaper"]=bool(re.search(r"cheaper|less expensive|lower price",t));c["reset"]=bool(re.search(r"start over|reset|new search",t))
    c["category"]=sorted({v for k,v in KW.items() if k in ws})
    col,ex=[],[]
    for i,w in enumerate(tk):
        if w in COLW:(ex if any(x in("not","no","without","except","avoid") for x in tk[max(0,i-2):i]) else col).append(COLW[w])
    c["colours"]=sorted(set(col));c["exclude_colours"]=sorted(set(ex))
    c["styles"]=sorted({s for s in STY if s in ws}|{s for w in ws for s in SYN.get(w,[])})
    c["room"]=next((v for k,v in ROOMS.items() if k in ws),None);c["occasion"]=next((v for k,v in OCC.items() if k in ws),None)
    c["keywords"]=[w for w in tk if len(w)>3];c["question"]="?" in m and bool(re.search(r"\b(is|does|what|which|how|can|material|size)\b",t))
    return c

def intent(m):
    r=rules(m)
    try:
        j=json.loads(re.search(r"\{.*\}",llm(f"Extract shopping constraints from the customer message as JSON with keys: max_price(int|null), category(list from {CATS}), colours(list from {COLS}), exclude_colours(list), styles(list from {STY}), room(one of {sorted(set(ROOMS.values()))}|null), occasion(housewarming|gifting|festive|null), cheaper(bool), reset(bool), question(bool, true if asking about previously shown products). JSON only.",m),re.S)[0])
        for k,v in j.items():
            if v and k in r:r[k]=v
        r["category"]=[x for x in r["category"] if x in CATS];r["colours"]=[x for x in r["colours"] if x in COLS];r["exclude_colours"]=[x for x in r["exclude_colours"] if x in COLS]
    except Exception:pass
    return r

def merge(s,n):
    s=dict(s or {})
    if n.get("reset"):s={}
    for k in("category","colours","exclude_colours","styles","room","occasion","max_price"):
        if n.get(k):s[k]=n[k]
    if n.get("cheaper") and not n.get("max_price"):s["max_price"]=(s["last_min"]-1 if s.get("last_min") else int((s.get("max_price") or 2000)*.75))
    return s

def filt(c):
    return [p for p in P if p["stock"]>0 and not(c.get("max_price") and p["price"]>c["max_price"]) and not(c.get("category") and p["category"] not in c["category"])
      and not(c.get("colours") and p["colour"] not in c["colours"]) and p["colour"] not in c.get("exclude_colours",[])]
def score(p,c):
    w=set(re.findall(r"\w+",(p["name"]+" "+p["description"]+" "+p["material"]).lower()))
    return 2*len(set(c.get("styles",[]))&set(p["styles"]))+2*(c.get("room") in p["rooms"])+2*(c.get("occasion") in p["occasions"])+len(w&set(c.get("keywords",[])))
def retrieve(c):
    c=dict(c);notes=[]
    for step in[None,"colours","category","max_price"]:
        if step=="max_price":
            if not c.get("max_price"):continue
            c["max_price"]=int(c["max_price"]*1.25);notes.append(f"stretched your budget slightly to ₹{c['max_price']:,}")
        elif step:
            if not c.get(step):continue
            c.pop(step);notes.append(f"dropped the {step.rstrip('s')} requirement")
        r=sorted(filt(c),key=lambda p:-score(p,c))
        if r:
            seen=set();u=[p for p in r if not(p["name"] in seen or seen.add(p["name"]))]
            return(u+[p for p in r if p not in u])[:4],notes
    return [],notes
def pairs(prods,s):
    if not prods:return []
    top=prods[0];out=[]
    for cat in COMP[top["category"]]:
        r=sorted(filt({"category":[cat],"max_price":s.get("max_price")}) or filt({"category":[cat]}),key=lambda p:-score(p,{"styles":top["styles"]}))
        if r:out.append(r[0])
    return out

def say(msg,prods,s,notes,miss,qa):
    facts=json.dumps([{k:p[k] for k in("name","price","colour","material","styles","rooms","stock","description")} for p in prods],ensure_ascii=False)
    try:return llm("You are Muse, a home-decor shopping assistant for Morrow & Muse, a fictional demo store. Use ONLY the products provided; never invent products, prices or facts. Under 80 words, warm, explain why each product fits the customer's needs, and honestly mention anything relaxed or not stocked.",f"Customer: {msg}\nConstraints: {s}\nRelaxed: {notes}\nNot stocked: {miss}\nAnswering about previously shown items: {qa}\nProducts: {facts}")
    except Exception:pass
    if not prods:return "I couldn't find anything in the catalogue that fits"+(f" ({', '.join(miss)} isn't something we stock)" if miss else "")+". Try another category, colour or budget?"
    if qa:return " ".join(f"{p['name']} ({p['colour']}): {p['description']} ₹{p['price']:,}." for p in prods[:3])
    return f"Here are {len(prods)} picks from the catalogue"+(f" (I {', and '.join(notes)})" if notes else "")+". "+" ".join(f"{p['name']} in {p['colour'].lower()} (₹{p['price']:,}) is {p['styles'][0]} and suits the {p['rooms'][0]}." for p in prods[:3])

@app.get("/api/products")
def products(q:str="",category:str="",max_price:int=0,colour:str="",in_stock:bool=False):
    q=q.lower()
    return [p for p in P if(not category or p["category"]==category)and(not max_price or p["price"]<=max_price)and(not colour or p["colour"]==colour)and(not in_stock or p["stock"]>0)and(not q or q in(p["name"]+p["description"]+p["material"]).lower())]
@app.get("/api/products/{pid}")
def product(pid:str):
    if pid not in BY:raise HTTPException(404)
    return BY[pid]
class Chat(BaseModel):
    message:str;state:dict={}
@app.post("/api/chat")
def chat(b:Chat):
    n=intent(b.message);s=merge(b.state,n);last=b.state.get("last_ids",[])
    miss=[w for w in UNSUP if re.search(rf"\b{w}s?\b",b.message.lower())]
    search=any(n.get(k) for k in("category","colours","max_price","cheaper","exclude_colours"))or(not n.get("question") and any(n.get(k) for k in("styles","room","occasion")))
    notes=[];qa=bool(n.get("question") and last and not search)
    if qa:prods=[BY[i] for i in last]
    elif miss and not search:prods=[]
    else:prods,notes=retrieve({**s,"keywords":n.get("keywords",[])})
    reply=say(b.message,prods,s,notes,miss,qa)
    s={k:v for k,v in s.items() if k not in("last_ids","last_min")}
    if prods and not qa:s["last_ids"]=[p["id"] for p in prods];s["last_min"]=min(p["price"] for p in prods)
    elif last:s["last_ids"]=last
    return {"reply":reply,"products":prods,"pairs":[] if qa else pairs(prods,s),"state":s}

# ---------- Room styling, collections, looks, quiz ----------
from collections import Counter
SLOTS={"Seating":["chair"],"Table":["table"],"Lighting":["lamp","pendant"],"Wall":["mirror","art"],"Rug":["rug"],"Soft furnishings":["cushion","throw"],"Accent":["vase","planter","candle"],"Tableware":["bowl","mug"]}
WT={"Seating":.25,"Table":.15,"Lighting":.14,"Wall":.12,"Rug":.17,"Soft furnishings":.08,"Accent":.07,"Tableware":.08}
RS={"living room":["Seating","Table","Lighting","Wall","Rug","Soft furnishings","Accent"],"bedroom":["Table","Lighting","Wall","Rug","Soft furnishings","Accent"],"dining":["Table","Lighting","Tableware","Wall","Accent"],"workspace":["Seating","Table","Lighting","Wall","Accent"],"entryway":["Table","Wall","Lighting","Rug","Accent"]}
HAVE={"Seating":"chair|sofa|couch","Table":"table|desk","Lighting":"lamp|light","Wall":"mirror|art|print","Rug":"rug|carpet"}
COLL={"The Minimalist Edit":lambda p:"minimal" in p["styles"],"Warm & Earthy":lambda p:"boho" in p["styles"] or p["colour"] in("Terracotta","Sand","Cocoa"),"Modern Eclectic":lambda p:"modern" in p["styles"],"The Statement Edit":lambda p:p["kind"] in("mirror","pendant","art","rug") or p["colour"]=="Golden"}
class Room(BaseModel):
    room:str="living room";budget:int=20000;style:str="";width:float=0;length:float=0;notes:str=""
def pick(slot,c,cap):
    return sorted([p for p in filt({"max_price":cap}) if p["kind"] in SLOTS[slot]],key=lambda p:(-score(p,c),p["price"]))
def build(b):
    c={"styles":[b.style] if b.style in STY else [],"room":b.room}
    sl=[s for s in RS.get(b.room,RS["living room"]) if not(HAVE.get(s) and re.search(HAVE[s],b.notes.lower()))]
    if b.width and b.length and b.width*b.length<90:sl=[s for s in sl if s!="Rug"]
    ws=sum(WT[s] for s in sl) or 1;items=[]
    for s in sl:
        r=pick(s,c,int(b.budget*WT[s]/ws*1.3)) or sorted(pick(s,c,None),key=lambda p:p["price"])[:1]
        if r:items.append({"slot":s,"product":r[0]})
    while sum(i["product"]["price"] for i in items)>b.budget:
        for i in sorted(items,key=lambda i:-i["product"]["price"]):
            a=pick(i["slot"],c,i["product"]["price"]-1)
            if a:i["product"]=a[0];break
        else:break
    tot=sum(i["product"]["price"] for i in items);names=", ".join(i["product"]["name"] for i in items)
    try:why=llm("You are Muse, an interior stylist for the fictional store Morrow & Muse. In under 70 words explain why these catalogue pieces work together. Use only the facts given.",f"Room: {b.room} {b.width}x{b.length}ft, style: {b.style}, budget ₹{b.budget}, existing: {b.notes}\nPieces: {json.dumps([{k:i['product'][k] for k in('name','colour','material','styles')} for i in items])}")
    except Exception:why=f"A {b.style or 'cohesive'} {b.room} built from {names}. Pieces share {'/'.join(sorted({s for i in items for s in i['product']['styles']})[:2])} styling and a warm, layered palette."
    return {"items":items,"total":tot,"budget":b.budget,"fits":tot<=b.budget,"why":why,"skipped":[s for s in RS.get(b.room,[]) if s not in sl]}
@app.post("/api/room")
def room(b:Room):return build(b)
@app.get("/api/alternatives")
def alts(slot:str,max_price:int=0,style:str="",exclude:str=""):
    ex=exclude.split(",");return[p for p in pick(slot,{"styles":[style]} if style else {},max_price or None) if p["id"] not in ex][:6]
@app.get("/api/collections")
def collections():return{k:[p for p in P if f(p)] for k,f in COLL.items()}
@app.get("/api/looks")
def looks():
    return[{"name":n,"room":r,"style":s,**build(Room(room=r,budget=bd,style=s))} for n,r,s,bd in[("The Quiet Living Room","living room","minimal",30000),("The Warm Bedroom","bedroom","boho",18000),("The Modern Study","workspace","modern",22000)]]
@app.get("/api/complete/{pid}")
def complete(pid:str):
    if pid not in BY:raise HTTPException(404)
    p=BY[pid];r=pairs([p],{});return{"products":r,"why":f"Chosen to match the {p['styles'][0]} style of the {p['name']} from different categories."}
QZ=[{"q":"Which room feels most like home?","o":[("Bare, airy and uncluttered",{"styles":["minimal","japandi"]}),("Layered with plants and texture",{"styles":["boho"]}),("Bold pieces and sharp lines",{"styles":["modern"]}),("Timeless and symmetrical",{"styles":["classic"]})]},
{"q":"Pick a colour mood","o":[("Ivory and sand",{"colours":["Ivory","Sand"]}),("Terracotta and sage",{"colours":["Terracotta","Sage"]}),("Cocoa and sky blue",{"colours":["Cocoa","Sky Blue"]}),("Golden accents",{"colours":["Golden"]})]},
{"q":"Favourite materials","o":[("Linen and boucle",{"keywords":["linen","boucle"]}),("Rattan, jute and wood",{"keywords":["rattan","jute","oak"]}),("Stoneware and ceramic",{"keywords":["stoneware","ceramic"]}),("Brass and metal",{"keywords":["brass","metal"]})]},
{"q":"Furniture style","o":[("Low, simple lines",{"styles":["minimal","japandi"]}),("Curved and organic",{"styles":["boho","modern"]}),("Traditional with detail",{"styles":["classic"]})]},
{"q":"The atmosphere you want","o":[("Calm and quiet",{"styles":["japandi","minimal"]}),("Cosy and lived-in",{"styles":["boho","classic"]}),("Energetic and creative",{"styles":["modern"]}),("Refined and elegant",{"styles":["classic","modern"]})]}]
PROF={"minimal":("The Minimalist","You like calm, edited rooms where every piece earns its place.","The Minimalist Edit"),"japandi":("The Quiet Naturalist","You favour natural materials, soft light and restraint.","The Minimalist Edit"),"boho":("The Warm Collector","You layer texture, plants and earthy colour for a lived-in home.","Warm & Earthy"),"modern":("The Modern Eclectic","You mix sharp lines with confident, expressive pieces.","Modern Eclectic"),"classic":("The Timeless Host","You prefer refined, symmetrical rooms with lasting pieces.","The Statement Edit")}
@app.get("/api/quiz")
def quiz():return[{"q":q["q"],"options":[o[0] for o in q["o"]]} for q in QZ]
class Ans(BaseModel):answers:list[int]
@app.post("/api/quiz")
def quiz_result(a:Ans):
    st=Counter();col=[];kw=[]
    for q,i in zip(QZ,a.answers):
        t=q["o"][min(i,len(q["o"])-1)][1];st.update(t.get("styles",[]));col+=t.get("colours",[]);kw+=t.get("keywords",[])
    top=[s for s,_ in st.most_common(2)] or ["minimal"];n,d,cn=PROF[top[0]];c={"styles":top,"keywords":kw}
    seen=set();r=[]
    for p in sorted([p for p in P if p["stock"]>0],key=lambda p:-(score(p,c)+3*(p["colour"] in col))):
        if p["name"] not in seen:seen.add(p["name"]);r.append(p)
    return{"profile":{"name":n,"desc":d,"styles":top,"colours":sorted(set(col))},"products":r[:8],"collection":cn}

dist_dir = Path(__file__).resolve().parents[2] / "apps" / "storefront" / "dist"
if dist_dir.is_dir():
    dist_dir = dist_dir.resolve()
    app.mount("/assets", StaticFiles(directory=str(dist_dir / "assets")), name="assets")

    @app.get("/{path:path}")
    def serve_frontend(path: str):
        requested = (dist_dir / path).resolve()
        try:
            requested.relative_to(dist_dir)
        except ValueError:
            return FileResponse(dist_dir / "index.html")
        if requested.is_file():
            return FileResponse(requested)
        return FileResponse(dist_dir / "index.html")
