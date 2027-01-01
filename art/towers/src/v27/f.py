exec(open('e.py').read().split("def headdress")[0])
EL.update({'W':C('#4aa8ee'),'D':C('#9b6bd6')})
SKIN2=R('#1c2a54','#46649c','#7c9cd0'); ROBE=R('#1c3a5c','#3a7ca8','#8cd0e4'); CLOTH=R('#3a2012','#80522c','#bc8850')
PUR=R('#24103c','#5c34a0','#a07cec'); LIT=R('#a86c08','#ffd02c','#fff6b0'); TEAL=R('#0c3c3c','#1c8078','#5cd0c0')
def legs(a,cx,foot,w,m,h=13):
    for s in (-1,1):
        a.limb([(cx+s*3,foot-h),(cx+s*(6+w),foot-h//2-1),(cx+s*(6+w),foot-2)],4+w,m)
        x=cx+s*(6+w); a.sh([(x-2,foot),(x+2,foot),(x+2+s,foot+2),(x-2+s,foot+2)],m)
def torso(a,cx,ty,w,m):
    a.sh([(cx-8-w,ty),(cx+8+w,ty),(cx+6,ty+7),(cx+4,ty+14),(cx-4,ty+14),(cx-6,ty+7)],m,hi=[(cx-7,ty+1),(cx-2,ty+1),(cx-4,ty+8),(cx-5,ty+6)])
def khố(a,cx,ty,m,flap,L=23):
    a.sh([(cx-6,ty+13),(cx+6,ty+13),(cx+7,ty+17),(cx-7,ty+17)],m)
    a.sh([(cx-3,ty+16),(cx+3,ty+16),(cx+4,ty+L),(cx,ty+L+2),(cx-4,ty+L)],flap); a.ln([(cx-6,ty+14),(cx+6,ty+14)],BRZ[2])
def face(a,cx,hy,beard=None):
    a.el([cx-4,hy-4,cx+4,hy+5],SKIN)
    a.ln([(cx-3,hy),(cx-1,hy)],HAIR[0]); a.ln([(cx+1,hy),(cx+3,hy)],HAIR[0]); a.px(cx-2,hy+1,OUT); a.px(cx+2,hy+1,OUT)
    if beard: a.sh([(cx-2,hy+3),(cx+2,hy+3),(cx,hy+7)],beard)
def spark(a,pts,c=None):
    for x,y in pts: a.ln([(x-1,y),(x+1,y)],c or BRZ[2]); a.ln([(x,y-1),(x,y+1)],c or BRZ[2])
def swirl(a,cx,cy,rx,ry,col=WH):
    a.d.arc([cx-rx,cy-ry,cx+rx,cy+ry],20,300,fill=OUT,width=4); a.d.arc([cx-rx,cy-ry,cx+rx,cy+ry],20,300,fill=col[1],width=2)
    a.d.arc([cx-rx//2,cy-ry//2,cx+rx//2+1,cy+ry//2+1],180,80,fill=col[2],width=2)
# ---- Than Gio: khong dau, quat lon
def gio(k):
    a=A(); a.ped('LWF',[22,27][k])
    ty=[27,23][k]; cx=34
    if k:
        swirl(a,32,50,26,7,ROBE); swirl(a,32,45,19,6); swirl(a,52,14,9,9); swirl(a,12,48,8,6)
    legs(a,cx,52,k,SKIN)
    torso(a,cx,ty,k,ROBE); khố(a,cx,ty,ROBE,TEAL)
    a.ln([(cx-5,ty+1),(cx+3,ty+12)],BRZ[2],2)
    # co ao + xoay gio thay cho dau
    a.sh([(cx-5,ty),(cx,ty-3),(cx+5,ty),(cx,ty+3)],TEAL)
    swirl(a,cx,ty-8,6+k,5+k); spark(a,[(cx-9-k,ty-10),(cx+10+k,ty-6)],WH[2])
    # quat
    fx,fy=15,[24,19][k]; r=[12,16][k]
    a.d.pieslice([fx-r,fy-r,fx+r,fy+r],150,330,fill=TEAL[1],outline=OUT)
    a.d.pieslice([fx-r+3,fy-r+3,fx+r-3,fy+r-3],150,330,fill=ROBE[2],outline=TEAL[0])
    import math
    for an in range(165,330,27):
        a.ln([(fx,fy),(fx+math.cos(math.radians(an))*(r-1),fy+math.sin(math.radians(an))*(r-1))],TEAL[0])
    a.d.arc([fx-r,fy-r,fx+r,fy+r],150,330,fill=BRZ[2],width=1)
    a.ln([(fx,fy),(fx+5,fy+9)],OUT,4); a.ln([(fx,fy),(fx+5,fy+9)],WOOD[2],2)
    a.limb([(cx-7-k,ty+2),(cx-14,ty+9),(fx+5,fy+9)],4+k,SKIN); a.el([fx+3,fy+7,fx+8,fy+12],SKIN)
    a.limb([(cx+7+k,ty+2),(cx+14+k,ty+5),(cx+17+k,ty-2)],4+k,SKIN); a.el([cx+15+k,ty-6,cx+20+k,ty-1],SKIN)
    for s in (-1,1): a.ln([(cx+s*(11+k),ty+4),(cx+s*(12+k),ty+7)],BRZ[2],2)
    return a
def drum(a,x,y,r):
    a.el([x-r,y-r,x+r,y+r],RED); a.el([x-r+2,y-r+2,x+r-2,y+r-2],R('#6a4a20','#e8c890','#fff0c8'))
def bolt(a,pts,br=None):
    n=len(pts)-1
    def seg(p,q,col,w): a.d.line([p,q],fill=col,width=w)
    for i in range(n): seg(pts[i],pts[i+1],C('#2a6ad8'),max(3,5-i))
    for i in range(n): seg(pts[i],pts[i+1],C('#8ce4ff'),max(1,3-i))
    for i in range(n-1): seg(pts[i],pts[i+1],C('#ffffff'),1)
    if br:
        a.d.line(br,fill=C('#2a6ad8'),width=3); a.d.line(br,fill=C('#c8f4ff'),width=1)
# ---- Thien Loi: bua da, vong trong
def loi(k):
    import math
    a=A(); a.ped('LDF',[22,27][k])
    cx=33; ty=[24,23][k]
    angs=[200,270,340] if k==0 else [165,205,245,295,335,375]
    rr=[17,21][k]
    a.d.arc([cx-rr,ty-rr+2,cx+rr,ty+rr+2],angs[0],angs[-1],fill=BRZ[1],width=2)
    for an in angs: drum(a,cx+math.cos(math.radians(an))*rr,ty+2+math.sin(math.radians(an))*rr,4)
    legs(a,cx,52,1,SKIN2)
    torso(a,cx,ty,1,SKIN2); a.ln([(cx-3,ty+10),(cx+3,ty+10)],SKIN2[0]); a.ln([(cx,ty+6),(cx,ty+12)],SKIN2[0]); a.ln([(cx-5,ty+5),(cx+5,ty+5)],SKIN2[0])
    khố(a,cx,ty,PUR,RED)
    hy=ty-5
    for dx,dy in ((-10,-3),(-8,-9),(-3,-11),(3,-11),(8,-9),(10,-3)):
        a.sh([(cx+dx//3-3,hy),(cx+dx,hy+dy),(cx+dx//3+3,hy)],FIRE,hi=[(cx+dx//3,hy-1),(cx+dx*.7,hy+dy*.7),(cx+dx//3+1,hy-1)])
    a.el([cx-5,hy-4,cx+5,hy+6],SKIN2)
    for s in (-1,1): a.ln([(cx+s*4,hy-1),(cx+s*1,hy+1)],OUT); a.px(cx+s*2,hy+2,LIT[2])
    a.ln([(cx-2,hy+4),(cx+2,hy+4)],OUT); a.px(cx-2,hy+3,WH[2]); a.px(cx+2,hy+3,WH[2])
    # bua da
    hx,h_y=13,[15,11][k]; s=[0,2][k]
    a.ln([(hx,h_y),(17,ty+15)],OUT,4); a.ln([(hx,h_y),(17,ty+15)],WOOD[1],2)
    a.sh([(hx-9-s,h_y+2),(hx-5,h_y-5-s),(hx+5+s,h_y-3),(hx+6+s,h_y+4),(hx-3,h_y+7)],STN,hi=[(hx-5,h_y-3-s),(hx+3,h_y-2),(hx-5,h_y+1)])
    a.ln([(hx-1,h_y-4),(hx+2,h_y+5)],BRZ[2],2)
    a.limb([(cx-8,ty+2),(cx-14,ty+9),(16,ty+10)],5,SKIN2); a.el([13,ty+8,19,ty+13],SKIN2)
    a.limb([(cx+8,ty+2),(cx+15,ty+7),(cx+18,ty)],5,SKIN2); a.el([cx+15,ty-4,cx+21,ty+2],SKIN2)
    bolt(a,[(cx+18,ty-3),(cx+25,ty-8),(cx+20,ty-13),(cx+27,ty-18),(cx+25,ty-23)],[(cx+25,ty-8),(cx+30,ty-7),(cx+29,ty-2)]); a.el([cx+16,ty-5,cx+20,ty-1],R('#2a6ad8','#c8f4ff','#ffffff'))
    if k:
        bolt(a,[(14,34),(5,39),(10,43),(2,48),(5,54)],[(5,39),(1,34)]); bolt(a,[(52,32),(60,37),(55,42),(62,47),(58,54)],[(55,42),(50,47),(53,50)]); spark(a,[(5,26),(59,30),(46,50)],LIT[2])
    else: spark(a,[(57,26),(8,32)],LIT[2])
    return a
def rock(a,x,y,w,h,alt=0):
    m=PALE if alt<2 else JADE
    a.sh([(x+2,y),(x+w-3,y-1),(x+w,y+2),(x+w-1,y+h),(x+1,y+h),(x,y+3)],m,hi=[(x+2,y+1),(x+w-4,y+1),(x+w//2,y+2),(x+2,y+3)])
PALE=R('#54607c','#c4d0e4','#ffffff'); JADE=R('#0e4a54','#2ca0a0','#9cf0dc')
MOSSY=R('#37465a','#6e8496','#9fb4c0'); MOSS=R('#2e6a38','#58a04a','#90cc60')
def cloud(a,x,y,w=13):
    a.d.ellipse([x,y,x+w,y+5],fill=WH[1],outline=WH[0]); a.d.ellipse([x+3,y-3,x+w-4,y+3],fill=WH[2])
# ---- Than Tru Troi: khong lo, dap cot
def tru(k):
    a=A(); a.ped('DWE',[22,27][k])
    top=[27,3][k]; px0=43
    y=51; i=0
    while y>top:
        h=7; w=15-(i%2)*2; hh=min(h,y-top); jx=px0+[0,2,-1,1][i%4]; ww=w+[1,-2,2,-1][i%4]
        a.sh([(jx+2,y-hh),(jx+ww-3,y-hh),(jx+ww,y-hh+3),(jx+ww-1,y),(jx+1,y),(jx,y-hh+2)],MOSSY,hi=[(jx+2,y-hh+1),(jx+6,y-hh+1),(jx+6,y-2),(jx+2,y-3)])
        if i%2==0: a.d.line([(jx+2,y-hh),(jx+7+i,y-hh)],fill=MOSS[1],width=2); a.px(jx+3,y-hh+2,MOSS[1]); a.px(jx+4,y-hh+2,MOSS[0])
        else: a.d.line([(jx+ww-7,y-hh),(jx+ww-3,y-hh)],fill=MOSS[1],width=2); a.px(jx+ww-4,y-hh+2,MOSS[0])
        if hh>5: a.d.line([(jx+7+i%3*2,y-hh+3),(jx+9+i%3*2,y-hh+5),(jx+8+i%3*2,y-2)],fill=MOSSY[0])
        y-=h; i+=1
    a.sh([(px0-2,top+3),(px0+2,top-3),(px0+14,top-3),(px0+18,top+3)],BRZ,hi=[(px0+1,top),(px0+4,top-2),(px0+12,top-2),(px0+13,top)])
    if k:
        cloud(a,2,4,16); cloud(a,50,30,12)
        for x in (6,14): a.sh([(x,56),(x+3,51),(x+7,53),(x+9,56)],WAT)
    cx=24; ty=[29,25][k]; w=1+k
    legs(a,cx,52,w,SKIN,13+k*2)
    torso(a,cx,ty,w+1,SKIN); a.ln([(cx,ty+6),(cx,ty+12)],SKIN[0]); a.ln([(cx-5,ty+5),(cx+5,ty+5)],SKIN[0])
    khố(a,cx,ty,CLOTH,ROCK,22+k*3)
    hy=ty-4
    a.sh([(cx-7,hy-2),(cx-4,hy-7),(cx+4,hy-7),(cx+7,hy-2),(cx+8,hy+7),(cx-8,hy+7)],HAIR)
    face(a,cx+1,hy,HAIR); a.ln([(cx-4,hy-4),(cx+5,hy-4)],BRZ[1],2)
    # hai tay nang tang da qua dau de dat len cot
    rw,rh=[(20,9),(26,10)][k]; ry=hy-[14,16][k]; rx=cx-6
    ry=max(ry,1)
    for s in (-1,1): a.limb([(cx+s*(8+w),ty+2),(cx+s*(13+w),ty-4),(cx+s*(8+k*2),ry+rh)],5+k,SKIN)
    rock(a,rx-k*3,ry,rw,rh,1)
    for s in (-1,1): a.el([cx+s*(8+k*2)-3,ry+rh-2,cx+s*(8+k*2)+3,ry+rh+3],SKIN)
    if k: spark(a,[(36,2),(60,16)])
    return a
def arrow(a,x,y,L=14,glow=False):
    a.ln([(x,y),(x+L,y)],OUT,3); a.ln([(x,y),(x+L,y)],LIT[1] if glow else WOOD[2],1)
    a.sh([(x-5,y),(x,y-3),(x,y+3)],BRZ,hi=[(x-3,y),(x,y-1),(x,y)])
# ---- Cao Lo: no than
def caolo(k):
    a=A(); a.ped('LDE',[22,27][k])
    cx=43; ty=[25,23][k]
    if k: a.sh([(cx-6,ty),(cx+8,ty),(cx+16,50),(cx+6,46),(cx-2,50)],PUR)
    legs(a,cx,52,k,SKIN)
    torso(a,cx,ty,k,SKIN); khố(a,cx,ty,PUR,CLOTH)
    a.d.rectangle([cx-4,ty+2,cx+4,ty+8],fill=BRZ[1],outline=BRZ[0]); a.el([cx-2,ty+3,cx+2,ty+7],[BRZ[0],BRZ[2],BRZ[2]])
    hy=ty-5
    a.sh([(cx-5,hy-1),(cx+5,hy-1),(cx+6,hy+6),(cx-6,hy+6)],HAIR); face(a,cx,hy)
    a.sh([(cx-5,hy-2),(cx-3,hy-6),(cx+3,hy-6),(cx+5,hy-2)],BRZ); a.ln([(cx-6,hy-2),(cx+6,hy-2)],BRZ[2])
    for dx,dy in ((5,-8),(10,-6),(13,-2))[:2+k]:
        a.ln([(cx+1,hy-5),(cx+dx,hy-5+dy)],OUT,4); a.ln([(cx+1,hy-5),(cx+dx,hy-5+dy)],WH[2],2)
    # no
    y=ty+7
    m=JADE if k==0 else R('#7a4a00','#ffc814','#fff8b0')
    r=[15,19][k]
    a.d.arc([15-7,y-r-1,15+15,y+r+1],108,252,fill=OUT,width=8); a.d.arc([15-6,y-r,15+14,y+r],110,250,fill=m[1],width=5); a.d.arc([15-6,y-r,15+14,y+r],112,248,fill=m[2],width=2)
    for t in (-1,1): a.el([15,y+t*(r-1)-3,21,y+t*(r-1)+3],m)
    a.ln([(15+2,y-r+2),(28,y)],WH[2]); a.ln([(15+2,y+r-2),(28,y)],WH[2])
    a.sh([(9,y-1),(36,y-2),(38,y+3),(28,y+3),(26,y+7),(22,y+6),(23,y+3),(9,y+2)],JADE if k==0 else RED)
    if k==0: arrow(a,8,y-3,20,True)
    else:
        for dy in (-9,-3,3): arrow(a,7,y+dy,17,True)
        a.el([29,y-3,34,y+2],[TEAL[0],TEAL[2],TEAL[2]]); spark(a,[(32,y-8),(3,y-14),(4,y+13),(33,4)],LIT[2])
    a.limb([(cx-7,ty+2),(cx-11,ty+9),(29,y+3)],4+k,SKIN); a.el([26,y+1,31,y+6],SKIN)
    a.limb([(cx+6,ty+3),(cx+5,ty+12),(35,y+2)],4+k,SKIN); a.el([33,y,38,y+5],SKIN)
    return a
def chung(a,x,y,s):
    a.d.rectangle([x,y,x+s,y+s-1],fill=GRN[1],outline=OUT); a.ln([(x+1,y+1),(x+s-1,y+1)],GRN[2])
    a.ln([(x+s//2,y),(x+s//2,y+s-1)],LIT[2]); a.ln([(x,y+s//2),(x+s,y+s//2)],LIT[2])
def giay(a,x,y):
    a.el([x,y,x+12,y+7],WH); a.d.ellipse([x+2,y+1,x+8,y+3],fill=WH[2])
    a.ln([(x+1,y+7),(x+11,y+7)],GRN[2],2)
def pot(a,x,y,w,h,k):
    for i,(dx,hh) in enumerate(((2,6),(w//2,9),(w-3,6))): a.flame(x+dx,y+h+1,0,-hh-k*2,3)
    a.sh([(x,y),(x+w,y),(x+w-1,y+h-4),(x+w-4,y+h-1),(x+4,y+h-1),(x+1,y+h-4)],BRZ,hi=[(x+2,y+2),(x+4,y+2),(x+4,y+h-5),(x+2,y+h-6)])
    a.d.ellipse([x-1,y-3,x+w+1,y+2],fill=BRZ[0],outline=OUT)
    for dx,hh in ((3,6),(w-4,6)): a.flame(x+dx,y+h+4,0,-hh,2)
# ---- Lang Lieu: banh chung, banh giay
def lieu(k):
    a=A(); a.ped('WFE',[22,27][k])
    cx=22; ty=[25,23][k]
    legs(a,cx,52,0,CLOTH)
    torso(a,cx,ty,0,CLOTH)
    a.sh([(cx-6,ty+12),(cx+6,ty+12),(cx+9,ty+22),(cx-9,ty+22)],CLOTH,hi=[(cx-5,ty+14),(cx-2,ty+14),(cx-4,ty+20),(cx-7,ty+20)])
    a.ln([(cx-4,ty+1),(cx,ty+6),(cx+4,ty+1)],WH[1],2); a.ln([(cx-6,ty+12),(cx+6,ty+12)],RED[2],2)
    hy=ty-5
    a.sh([(cx-5,hy-2),(cx+5,hy-2),(cx+5,hy+3),(cx-5,hy+3)],HAIR); face(a,cx,hy)
    a.el([cx-3,hy-9,cx+3,hy-3],HAIR); a.ln([(cx-5,hy-3),(cx+5,hy-3)],RED[2],2)
    if k==0:
        pot(a,39,39,16,13,0)
        chung(a,25,ty+1,12)
        a.limb([(cx-7,ty+2),(cx-9,ty+12),(25,ty+12)],4,CLOTH); a.el([23,ty+10,28,ty+15],SKIN)
        a.limb([(cx+7,ty+2),(cx+15,ty+9),(cx+16,ty+5)],4,CLOTH); a.el([cx+13,ty+2,cx+18,ty+7],SKIN)
        for x,y,r in ((42,31,3),(48,27,4),(53,32,2)): a.d.ellipse([x-r,y-r,x+r,y+r-1],fill=WH[1])
    else:
        pot(a,35,37,22,15,1)
        chung(a,37,27,9); chung(a,47,27,9); chung(a,42,18,9)
        giay(a,2,ty-7)
        a.limb([(cx-6,ty+2),(cx-13,ty+6),(cx-14,ty)],4,CLOTH); a.el([cx-17,ty-3,cx-11,ty+2],SKIN)
        a.limb([(cx+6,ty+2),(cx+12,ty+9),(35,ty+9)],4,CLOTH); a.el([33,ty+7,38,ty+12],SKIN)
        for x,y,r in ((54,12,4),(58,7,3),(38,12,3),(34,7,2)): a.d.ellipse([x-r,y-r,x+r,y+r-1],fill=WH[1])
        spark(a,[(8,10),(60,20),(30,6)])
    return a
names=[('gio','Thần Gió · Quang + Thủy + Hỏa',gio),('loi','Thiên Lôi · Quang + Ám + Hỏa',loi),('tru','Thần Trụ Trời · Ám + Thủy + Thổ',tru),('cao','Cao Lỗ · Quang + Ám + Thổ',caolo),('lieu','Lang Liêu · Thủy + Hỏa + Thổ',lieu)]
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
s=Image.new('RGB',(760,5*350+150),(38,52,44)); d=ImageDraw.Draw(s)
def put(n,x,y,sz,res=Image.NEAREST):
    im=Image.open(n+'.png').resize((sz,sz),res); s.paste(im,(x,y),im)
for row,(n,t,fn) in enumerate(names):
    y=row*350; d.text((20,y+10),t,font=ImageFont.truetype(F,26),fill=(255,255,255))
    for k in (0,1):
        fn(k).save(f'{n}{k+1}'); put(f'{n}{k+1}',30+k*380,y+40,320)
y=1750; d.text((20,y+6),'Cỡ thật trên điện thoại (dạng 1 và 2)',font=ImageFont.truetype(F,22),fill=(255,255,255))
for i,(n,_,_) in enumerate(names):
    for k in (0,1): put(f'{n}{k+1}',14+(i*2+k)*74,y+50,72,Image.LANCZOS)
s.save('tru ba dot 1.png')
