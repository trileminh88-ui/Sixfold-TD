exec(open('g.py').read().split("names=[('thuy'")[0])
JD=R('#063026','#0f7058','#34c494'); GD=R('#7a4600','#f0a818','#ffe874')
def P(a,pts,m,hi=None): a.sh(pts,m,hi=hi)
def line(a,pts,c,w=1): a.ln(list(pts),OUT,w+2); a.ln(list(pts),c,w)
def mir(pts): return [(64-x,y) for x,y in pts]
def shift(a,dx,dy):
    n=Image.new('RGBA',(64,64)); ped=a.base
    top=Image.new('RGBA',(64,64)); top.paste(a.im,(0,0))
    n.alpha_composite(ped); n.paste(top,(dx,dy),top); a.im=n; a.d=ImageDraw.Draw(n)
def hero(a,cx,ty,sx,small=True):
    foot=52; legs(a,cx,foot,1,SKIN,10 if small else 13); torso(a,cx,ty,1,DGN)
    for j in (3,6,9):
        for x in range(cx-6+(j%2)*2,cx+6,4): a.d.arc([x-2,ty+j-2,x+2,ty+j+2],0,180,fill=DGN[0])
    khố(a,cx,ty,DGN,RED,22 if small else 23); a.ln([(cx-7,ty+1),(cx+7,ty+1)],BRZ[2],2)
    for s in (-1,1): a.el([cx+s*10-3,ty-2,cx+s*10+3,ty+4],BRZ)
    hy=ty-5
    a.sh([(cx-6,hy-2),(cx+6,hy-2),(cx+7,hy+7),(cx-7,hy+7)],HAIR); face(a,cx,hy,HAIR)
    a.sh([(cx-5,hy-2),(cx-6,hy-8),(cx-2,hy-5),(cx,hy-9),(cx+2,hy-5),(cx+6,hy-8),(cx+5,hy-2)],BRZ,hi=[(cx-4,hy-3),(cx,hy-6),(cx+4,hy-3)])
    top=ty-14
    line(a,[(sx,top+8),(sx,52)],RED[2],2); a.sh([(sx,top),(sx+4,top+8),(sx,top+12),(sx-4,top+8)],STEEL,hi=[(sx,top+2),(sx,top+10),(sx-3,top+8)])
    a.limb([(cx-8,ty+2),(cx-13,ty+9),(sx,ty+5)],5,SKIN); hand(a,sx,ty+5)
    a.limb([(cx+8,ty+2),(cx+13,ty+8),(cx+8,ty+12)],5,SKIN); hand(a,cx+8,ty+12)
def llqA():
    a=A(); p=A(); p.ped('LWN',27); a.base=p.im
    # MOT than lien: co -> ben phai -> vong duoi chan -> duoi ben trai
    pts=[(36,14),(50,22),(58,31),(56,40),(49,44),(56,49),(50,53),(38,54),(24,54),(12,52),(6,45),(6,38),(10,33)]
    w=[9,9,9,9,8,8,8,8,7,6,5,3]
    def body(col,grow):
        for i,ww in enumerate(w):
            (x0,y0),(x1,y1)=pts[i],pts[i+1]; d=ww+grow
            a.d.line([(x0,y0),(x1,y1)],fill=col,width=d)
            for x,y in ((x0,y0),(x1,y1)): a.d.ellipse([x-(d-1)/2,y-(d-1)/2,x+(d-1)/2,y+(d-1)/2],fill=col)
    for x,y in ((59,25),(63,36),(60,51),(2,44),(3,36)): P(a,[(x-3,y+2),(x,y-4),(x+1,y),(x+3,y+1),(x,y+3)],FIRE)
    body(JD[0],2); body(JD[1],0)
    a.d.line(pts[:11],fill=JD[2],width=2,joint='curve')
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        mx,my=(x0+x1)//2,(y0+y1)//2; a.ln([(mx-1,my+1),(mx+1,my+3)],GD[1])
    P(a,[(10,35),(6,28),(11,30),(13,24),(14,31),(18,29),(12,36)],FIRE,hi=[(11,33),(12,28),(13,33)])
    # dau ve rieng lop tren
    body_layer=a.im; a.im=Image.new('RGBA',(64,64)); a.d=ImageDraw.Draw(a.im)
    for s,ff in ((1,lambda p:p),(-1,mir)):
        # bom lua
        for pts in ([(20,9),(6,4),(13,11),(2,13),(13,16),(5,23),(19,19)],):
            P(a,ff(pts),FIRE,hi=ff([(19,11),(9,7),(15,13),(6,14),(15,16),(10,20),(19,17)]))
        # sung nai
        line(a,ff([(25,6),(20,4),(15,2)]),GD[1],2); line(a,ff([(20,4),(11,4)]),GD[1],1)
    # dau: tran rong, mom to
    P(a,[(22,5),(28,2),(36,2),(42,5),(46,12),(42,17),(40,23),(24,23),(22,17),(18,12)],JD,hi=[(24,5),(29,3),(35,3),(40,5),(36,6),(32,8),(28,6)])
    P(a,[(29,4),(32,2),(35,4),(32,8)],GD)
    for s,ff in ((1,lambda p:p),(-1,mir)):
        P(a,ff([(19,8),(25,8),(31,12),(30,13),(23,11)]),GD,hi=ff([(21,9),(25,9),(29,11)]))   # long may xech
        P(a,ff([(23,11),(29,13),(27,15),(24,14)]),R('#c02800','#ffe030','#ffffff'))
        a.px(ff([(27,13)])[0][0],13,OUT)
        a.el([ff([(27,16)])[0][0]-2,15,ff([(27,16)])[0][0]+2,19],JD); a.px(ff([(27,17)])[0][0],17,OUT)
        line(a,ff([(25,18),(15,17),(9,22),(3,21),(1,26)]),GD[2],1)
    P(a,[(23,20),(41,20),(38,25),(26,25)],RED)
    for x in (25,28,36,39): a.sh([(x-1,20),(x+1,20),(x,23)],WH,hi=None)
    head=a.im; o=Image.new('RGBA',(64,64)); o.alpha_composite(a.base); o.alpha_composite(body_layer)
    o.paste(head,(0,-1),head); a.im=o; a.d=ImageDraw.Draw(o); hero(a,32,33,12)
    spark(a,[(4,40),(61,44),(32,0)],LIT[2])
    return a
def llqB():
    a=A(); p=A(); p.ped('LWN',27); a.base=p.im
    neck=[(50,53),(61,45),(58,35),(47,31),(45,23),(49,17)]
    for x,y in ((62,50),(64,39),(56,30),(53,25),(54,19)):
        P(a,[(x-4,y+1),(x+1,y-6),(x,y-2),(x+4,y-3),(x+1,y+3)],FIRE)
    a.limb(neck,11,JD)
    for (x0,y0),(x1,y1) in zip(neck,neck[1:]):
        for t in (.25,.75):
            x,y=int(x0+(x1-x0)*t),int(y0+(y1-y0)*t); a.ln([(x-5,y),(x-2,y+2)],GD[1],2)
    P(a,[(48,8),(60,1),(57,7),(64,8),(58,13),(64,19),(54,18),(58,25),(46,20)],FIRE,hi=[(50,10),(57,5),(54,10),(59,10),(54,14),(59,17),(50,16)])
    line(a,[(46,7),(50,3),(58,0)],GD[1],2); line(a,[(50,3),(48,0)],GD[1]); line(a,[(43,7),(41,2),(36,0)],GD[1],2)
    # dau nhin nghieng, ha mieng
    P(a,[(52,8),(45,5),(39,7),(34,7),(27,4),(24,9),(29,14),(40,15),(52,20)],JD,hi=[(44,7),(48,8),(43,9),(34,9),(28,7),(33,8),(39,8)])
    P(a,[(30,16),(43,15),(43,19),(35,23)],RED)
    P(a,[(45,18),(36,23),(27,24),(30,27),(41,26),(51,21)],JD,hi=[(40,23),(44,21),(34,25)])
    for x in (30,35,40): a.sh([(x-1,14),(x+1,14),(x,18)],WH)
    for x,y in ((31,23),(37,21)): a.sh([(x-1,y),(x+1,y),(x,y-3)],WH)
    P(a,[(36,7),(43,6),(48,11),(42,10)],GD)
    P(a,[(39,9),(45,11),(43,13),(40,12)],R('#c02800','#ffe030','#ffffff')); a.px(42,11,OUT)
    a.el([27,6,30,9],JD)
    line(a,[(27,10),(22,5),(16,6),(13,2)],GD[2]); line(a,[(29,14),(22,16),(20,22),(14,22)],GD[2])
    P(a,[(40,26),(45,31),(39,30),(40,34),(36,29),(34,33),(34,27)],GD)
    shift(a,-3,3); hero(a,21,30,6)
    spark(a,[(20,2),(58,56),(36,34)],LIT[2])
    return a
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
s=Image.new('RGB',(760,500),(38,52,44)); d=ImageDraw.Draw(s)
for i,(t,fn) in enumerate((('A · Rồng chầu chính diện',llqA),('B · Rồng ngẩng cao',llqB))):
    fn().save(f'rong{i}'); im=Image.open(f'rong{i}.png')
    x=10+i*380; d.text((x+6,8),t,font=ImageFont.truetype(F,24),fill=(255,255,255))
    b=im.resize((360,360),Image.NEAREST); s.paste(b,(x,40),b)
    c=im.resize((72,72),Image.LANCZOS); s.paste(c,(x+144,414),c)
s.save('rong llq.png')

old=llq
llq=lambda k: llqA() if k else old(0)
g=open('g.py').read(); exec(g[g.index("names=[('thuy'"):])
