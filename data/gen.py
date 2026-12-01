import json,random,os
random.seed(7);R=os.path.dirname(os.path.abspath(__file__))
IMG=R+"/../apps/storefront/public/img";os.makedirs(IMG,exist_ok=True)
COL={"Ivory":"#EDE4D3","Sand":"#D2BC98","Sky Blue":"#9DB8CC","Cocoa":"#6B5144","Terracotta":"#B5654A","Sage":"#A9B79B","Golden":"#C9A24B"}
def mix(a,b,t):
    a,b=[[int(h[i:i+2],16) for i in(1,3,5)] for h in(a,b)];return "#%02x%02x%02x"%tuple(int(x+(y-x)*t) for x,y in zip(a,b))
def svg(k,c,bg,alt):
    d=mix(c,"#49372F",.3);l=mix(c,"#FFFFFF",.35);g="#D1AD70";s="#A9B79B"
    S={"vase":f'<path d="M165 390Q120 300 172 235L182 160h36l10 75Q280 300 235 390Z" fill="{c}"/><path d="M200 160Q170 90 150 70M200 160Q215 80 250 60" stroke="{d}" stroke-width="4" fill="none"/><ellipse cx="150" cy="70" rx="14" ry="8" fill="{s}"/><ellipse cx="250" cy="60" rx="14" ry="8" fill="{s}"/>',
    "planter":f'<path d="M140 300h120l-18 90h-84z" fill="{c}"/><path d="M200 300Q150 220 160 170M200 300V140M200 300Q250 220 245 175" stroke="{s}" stroke-width="6" fill="none"/><ellipse cx="160" cy="165" rx="14" ry="26" fill="{s}"/><ellipse cx="200" cy="135" rx="14" ry="26" fill="{s}"/><ellipse cx="245" cy="170" rx="14" ry="26" fill="{s}"/>',
    "lamp":f'<rect x="196" y="250" width="8" height="140" fill="{d}"/><ellipse cx="200" cy="392" rx="45" ry="8" fill="{d}"/><path d="M145 250L170 160h60l25 90z" fill="{c}"/>',
    "pendant":f'<line x1="200" y1="0" x2="200" y2="170" stroke="{d}" stroke-width="3"/><path d="M110 270Q200 100 290 270z" fill="{c}"/><circle cx="200" cy="278" r="14" fill="{g}"/>',
    "mirror":f'<path d="M120 400V220a80 80 0 0 1 160 0V400z" fill="#DCE8EE" stroke="{c}" stroke-width="14"/><path d="M150 330L200 240" stroke="#fff" stroke-width="6" opacity=".6"/>',
    "art":f'<rect x="110" y="130" width="180" height="240" fill="#F4EFE6" stroke="{d}" stroke-width="8"/><circle cx="200" cy="230" r="50" fill="{c}"/><path d="M130 350Q200 260 270 350z" fill="{d}" opacity=".6"/>',
    "cushion":f'<path d="M110 280Q100 200 130 160Q200 140 270 160Q300 200 290 280Q300 340 270 370Q200 390 130 370Q100 340 110 280z" fill="{c}"/><path d="M130 200Q200 230 270 200" stroke="{d}" fill="none" stroke-width="3"/>',
    "throw":f'<rect x="100" y="220" width="200" height="160" rx="6" fill="{c}"/><rect x="100" y="260" width="200" height="10" fill="{d}"/><rect x="100" y="310" width="200" height="10" fill="{d}"/>',
    "rug":f'<path d="M80 380L120 300H280L320 380z" fill="{c}"/><path d="M110 360L135 315H265L290 360z" fill="none" stroke="{d}" stroke-width="4"/>',
    "bowl":f'<path d="M110 280Q200 420 290 280z" fill="{c}"/><ellipse cx="200" cy="280" rx="90" ry="14" fill="{l}"/>',
    "mug":f'<rect x="150" y="260" width="100" height="120" rx="10" fill="{c}"/><path d="M250 290q45 0 0 60" stroke="{c}" stroke-width="12" fill="none"/>',
    "candle":f'<rect x="160" y="270" width="80" height="110" rx="8" fill="{c}"/><path d="M200 200Q220 235 200 255Q180 235 200 200z" fill="{g}"/><line x1="200" y1="255" x2="200" y2="270" stroke="{d}" stroke-width="3"/>',
    "chair":f'<path d="M130 180Q200 140 270 180V290H130z" fill="{c}"/><rect x="115" y="285" width="170" height="40" rx="12" fill="{d}"/><path d="M135 325l-8 65M265 325l8 65" stroke="{d}" stroke-width="9"/>',
    "table":f'<ellipse cx="200" cy="270" rx="100" ry="22" fill="{c}"/><path d="M130 280l-12 110M270 280l12 110M200 290v100" stroke="{d}" stroke-width="9"/>'}
    sun=f'<circle cx="290" cy="120" r="70" fill="{l}" opacity=".5"/>' if alt else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 500"><rect width="400" height="500" fill="{bg}"/>{sun}<ellipse cx="200" cy="395" rx="110" ry="10" fill="#49372F" opacity=".12"/>{S[k]}</svg>'
F="Furniture";V,L,W,T,D,C="Vases & Planters","Lighting","Wall Art & Mirrors","Textiles","Tableware","Candles & Scent"
I=[(F,"Accent Armchair","chair","oak and boucle",["modern","boho"],["living room","bedroom","workspace"],5999,12999,["housewarming"]),
(F,"Round Side Table","table","oak",["minimal","japandi"],["living room","bedroom"],1999,4999,["housewarming"]),
(F,"Oak Coffee Table","table","solid oak",["classic","japandi","minimal"],["living room"],4999,10999,["housewarming"]),
(V,"Arch Ceramic Vase","vase","ceramic",["minimal","japandi"],["living room","entryway"],899,2299,["housewarming","gifting"]),
(V,"Fluted Bud Vase","vase","stoneware",["modern","minimal"],["dining","living room"],449,1199,["gifting"]),
(V,"Terracotta Planter","planter","terracotta",["boho","classic"],["living room","entryway"],599,1699,["housewarming"]),
(V,"Hammered Metal Planter","planter","brushed metal",["classic","modern"],["entryway","workspace"],799,1999,["housewarming"]),
(L,"Linen Shade Table Lamp","lamp","linen and wood",["classic","minimal"],["bedroom","living room"],1499,3499,["housewarming"]),
(L,"Rattan Dome Pendant","pendant","rattan",["boho","japandi"],["dining","living room"],2199,4999,["housewarming"]),
(L,"Brass Reading Lamp","lamp","brass",["modern","classic"],["workspace","bedroom"],1799,3999,["gifting"]),
(W,"Arched Wall Mirror","mirror","powder-coated metal",["modern","minimal"],["entryway","bedroom"],2499,5999,["housewarming"]),
(W,"Abstract Sun Print","art","cotton paper",["minimal","modern","japandi"],["living room","bedroom","workspace"],799,2499,["gifting","housewarming"]),
(T,"Linen Cushion Cover","cushion","linen",["minimal","boho","japandi"],["living room","bedroom"],349,899,["gifting","festive"]),
(T,"Boucle Throw Blanket","throw","boucle",["modern","minimal"],["bedroom","living room"],1299,2999,["gifting"]),
(T,"Jute Woven Rug","rug","jute",["boho","japandi"],["living room","bedroom"],2999,6999,["housewarming"]),
(D,"Stoneware Serving Bowl","bowl","stoneware",["minimal","japandi"],["dining"],599,1499,["gifting","festive"]),
(D,"Glazed Mug Set of 2","mug","glazed ceramic",["classic","minimal"],["dining","workspace"],499,1199,["gifting"]),
(C,"Soy Wax Jar Candle","candle","soy wax",["minimal","classic"],["bedroom","living room","workspace"],299,899,["gifting","festive","housewarming"]),
(C,"Ceramic Oil Diffuser","candle","ceramic",["japandi","modern"],["bedroom","workspace"],899,1999,["gifting"])]
out=[];n=0
for cat,name,k,mat,st,rm,lo,hi,oc in I:
    for cn in random.sample(list(COL),4):
        n+=1;pid=f"mm-{n:03d}";h=COL[cn]
        for j in(0,1):open(f"{IMG}/{pid}-{j+1}.svg","w").write(svg(k,h,["#F6F0E6","#CFDFE9"][j],j))
        out.append(dict(id=pid,kind=k,name=name,category=cat,colour=cn,colour_hex=h,material=mat,styles=st,rooms=rm,occasions=oc,price=max(149,int(random.randint(lo,hi)/100)*100-1),
        stock=0 if random.random()<.07 else random.randint(3,40),new=random.random()<.3,bestseller=random.random()<.25,
        description=f"{name} in {cn.lower()}, crafted from {mat}. A {st[0]} piece that suits the {rm[0]}; a good pick for {oc[0]}.",images=[f"/img/{pid}-1.svg",f"/img/{pid}-2.svg"]))
json.dump(out,open(R+"/../services/api/data/catalogue.json","w"),ensure_ascii=False,indent=1);print(len(out),"products")
