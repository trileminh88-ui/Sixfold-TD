import math,os
os.chdir('../v28')
exec(open('fix.py').read().split("# ================= Thanh Giong")[0])
os.chdir('../v27')
src=open('h.py').read().split("def llqB():")[0]
src=src.replace("exec(open('g.py').read().split(\"names=[('thuy'\")[0])", open('g.py').read().split("names=[('thuy'")[0])
def cut(s,a,new='pass'):
    assert a in s,a; return s.replace(a,new)
# thuy tinh
for a in ("a.ln([(tx,top+6),(tx,46)],OUT,4); a.ln([(tx,top+6),(tx,46)],BRZ[1],2)",
          "a.ln([(tx-6,top),(tx-5,top+7),(tx+5,top+7),(tx+6,top)],OUT,4); a.ln([(tx-6,top),(tx-5,top+7),(tx+5,top+7),(tx+6,top)],BRZ[2],2)",
          "a.ln([(tx,top-3),(tx,top+7)],OUT,4); a.ln([(tx,top-3),(tx,top+7)],BRZ[2],2)",
          "a.limb([(cx+7,ty+2),(cx+13,ty+9),(tx,ty+5)],4+k,SKIN); hand(a,tx,ty+5)",
# lac long quan 1
          "a.ln([(sx,8),(sx,52)],OUT,4); a.ln([(sx,8),(sx,52)],RED[2],2)",
          "a.sh([(sx,0),(sx+4,8),(sx,12),(sx-4,8)],STEEL,hi=[(sx,2),(sx,10),(sx-3,8)]); a.sh([(sx-3,12),(sx+3,12),(sx+1,17),(sx-4,18)],RED)",
          "a.limb([(cx-8,ty+2),(cx-13,ty+10),(sx,ty+6)],4+k,SKIN); hand(a,sx,ty+6)",
# lac long quan A
          "line(a,[(sx,top+8),(sx,52)],RED[2],2); a.sh([(sx,top),(sx+4,top+8),(sx,top+12),(sx-4,top+8)],STEEL,hi=[(sx,top+2),(sx,top+10),(sx-3,top+8)])",
          "a.limb([(cx-8,ty+2),(cx-13,ty+9),(sx,ty+5)],5,SKIN); hand(a,sx,ty+5)",
# chu dong tu
          "a.ln([(sx,top),(sx,52)],OUT,4); a.ln([(sx,top),(sx,52)],WOOD[2],2)",
          "if k==0: a.el([sx-4,top-6,sx+4,top+2],[BRZ[0],BRZ[2],LIT[2]])\n    else: non(a,sx,5,34,11); a.el([sx-2,1,sx+2,5],[BRZ[0],BRZ[2],LIT[2]])",
          "a.limb([(cx+7,ty+2),(cx+12,ty+9),(sx,ty+5)],4,BLU); hand(a,sx,ty+5)",
# mai an tiem
          "a.limb([(cx+7,ty+2),(cx+16,ty+3),(cx+17,ty-5)],4,SKIN); melon(a,cx+17,ty-14,10); hand(a,cx+16,ty-4)",
          "a.limb([(cx+7,ty+2),(cx+15,ty),(cx+15,ty-8)],4,SKIN); melon(a,cx+15,ty-14,7); hand(a,cx+14,ty-8)"):
    src=cut(src,a)
G={}; exec(src,G)
# thach sanh 1 khi cam dan: bo riu va hai tay
tssrc=src
for a in ("axe(a,14,[17,14][k],19,46,k)","a.limb([(cx-8,ty+2),(cx-14,ty+9),(17,ty+9)],5,SKIN); hand(a,17,ty+9)",
          "a.limb([(cx+8,ty+2),(cx+13,ty+9),(cx+8,ty+13)],5,SKIN); hand(a,cx+8,ty+13)"):
    tssrc=cut(tssrc,a)
H={}; exec(tssrc,H)
isrc=open('i.py').read()
isrc=isrc.split("# ---- Than Mua")[0].replace("exec(open('g.py').read().split(\"names=[('thuy'\")[0])", open('g.py').read().split("names=[('thuy'")[0])
for a in ("a.limb([(cx+7,ty+2),(cx+12,ty+9),(cx+17,ty+4)],4,ROBER); hand(a,cx+17,ty+4)",
          "axe(a,11,ty-7,17,50,0)","a.limb([(cx-7,ty+2),(cx-11,ty+10),(15,ty+8)],4,SKIN); hand(a,15,ty+8)"):
    isrc=cut(isrc,a)
I={}; exec(isrc,I)
def sprite(ns,a,name):
    a.save('b_'+name); return Image.open('b_'+name+'.png').convert('RGBA')
SP={}
for k in (0,1):
    SP['thuy',k]=sprite(G,G['thuytinh'](k),f'thuy{k}')
    SP['llq',k]=sprite(G,G['llq'](0) if k==0 else G['llqA'](),f'llq{k}')
    SP['cdt',k]=sprite(G,G['cdt'](k),f'cdt{k}')
    SP['mat',k]=sprite(G,G['mat'](k),f'mat{k}')
    SP['ts',k]=sprite(G,G['thachsanh'](k),f'ts{k}')
    SP['tsb',k]=sprite(H,H['thachsanh'](k),f'tsb{k}')
    SP['tao',k]=sprite(I,I['tao'](k),f'tao{k}')
    SP['cuoi',k]=sprite(I,I['cuoi'](k),f'cuoi{k}')
IRON,STEEL,RED,WOOD,WAT,WH=G['IRON'],G['STEEL'],G['RED'],G['WOOD'],G['WAT'],G['WH']
ROBER=I['ROBER']
def put(s,im,dx=0,dy=0):
    s.alpha_composite(im.crop((0,46,64,64)),(86,56))
    lay=Image.new('RGBA',(W_,H_+16)); lay.alpha_composite(im.crop((0,0,64,50)),(86+dx,10+dy+8)); s.alpha_composite(lay.crop((0,8,W_,8+H_)))
def keys(t,K):
    ts=sorted(K)
    if t<=ts[0]: return K[ts[0]]
    for a,b in zip(ts,ts[1:]):
        if a<=t<=b:
            u=(t-a)/(b-a); return tuple(x+(y-x)*u for x,y in zip(K[a],K[b]))
    return K[ts[-1]]
def S(x,y): return (86+x,10+y)
def arm(a,sh,hd,w=4,m=SKIN,bow=4):
    a.limb([sh,((sh[0]+hd[0])/2,(sh[1]+hd[1])/2+bow),hd],w,m); a.el([int(hd[0])-2,int(hd[1])-2,int(hd[0])+3,int(hd[1])+3],SKIN)
def hpbar(d,x,y,frac,flash=False):
    d.rectangle([x-8,y,x+8,y+3],fill=C('#140c10'))
    d.rectangle([x-7,y+1,x-7+int(14*frac),y+2],fill=C('#ffffff' if flash else '#58d050'))
def ell(d,x,y,rx,ry,**kw):
    if rx>=1 and ry>=1: d.ellipse([x-rx,y-ry,x+rx,y+ry],**kw)
# ================= 1 Thuy Tinh
def trident(a,hd,ang,k):
    top=pol(hd,ang,20+3*k); butt=pol(hd,ang,-16)
    a.ln([butt,top],BRZ[0],4); a.ln([butt,top],BRZ[1],2)
    b1,b2=pol(top,ang+90,5+k),pol(top,ang-90,5+k)
    for p in ([b1,b2],[b1,pol(b1,ang,7)],[b2,pol(b2,ang,7)],[top,pol(top,ang,10)]):
        a.ln(p,BRZ[0],4); a.ln(p,BRZ[2],2)
    return pol(top,ang,10)
def fx_thuy(s,k,t):
    cx,ty=[34,38][k],23
    tg=[(20,62),(42,66),(62,60)]
    d=ImageDraw.Draw(s)
    wx=96-(t-12)*11 if t>=12 else 999
    if t>=16:
        u=min(1,(t-16)/3)*(1 if t<22 else (24-t)/3)
        for r,col in ((17,'#1c4c9c'),(12,'#3474cc'),(7,'#122c6c')):
            ell(d,42,70,r*u*(1.2+.2*k),r*.42*u,fill=C(col))
        for i in range(3):
            a0=t*50+i*120; r=13*u
            if r>3: d.arc([42-r,70-r*.42,42+r,70+r*.42],a0,a0+80,fill=C('#d8f0ff'))
    for i,p in enumerate(tg):
        lift=max(0,8-abs(wx-p[0])//2) if t>=12 else 0
        if i==1 and t>=17:
            dip=min(12,(t-16)*3)
            lay=Image.new('RGBA',(W_,H_)); creep(lay,p[0]+(2 if t%2 else -2),p[1]+dip,False)
            s.alpha_composite(lay.crop((0,0,W_,71)),(0,0)); d=ImageDraw.Draw(s)
            if t<23: d.arc([p[0]-10,67,p[0]+10,73],0,180,fill=C('#d8f0ff'),width=2)
        else: creep(s,p[0],p[1]-int(lay_(lift)),lift>4); d=ImageDraw.Draw(s)
    dx,dy,ang=keys(t,{0:(16,5,-90),6:(16,5,-90),9:(12,-1,-68),11:(12,-1,-68),13:(2,6,-168),18:(2,6,-168),22:(16,5,-90)})
    put(s,SP['thuy',k],0,int(keys(t,{0:(0,),9:(-2,),13:(2,),18:(0,)})[0]))
    a=layer(); sh=S(cx+7,ty+2); hd=S(cx+dx,ty+dy)
    tip=trident(a,hd,ang,k); arm(a,sh,hd,4+k); stamp(s,a); d=ImageDraw.Draw(s)
    if 11<=t<=13: star(d,(int(tip[0]),int(tip[1])),4+2*(t-11),C('#9cd8ff'))
    if 12<=t<=19:
        g=min(1,(t-11)/2)*(1 if t<18 else .6)
        for wxx,sc in ((wx,1),)+(((wx+22,.65),) if k else ()):
            h=(20+7*k)*g*sc; x=wxx; y=72
            d.polygon([(x+22*sc,y),(x+12*sc,y-h*.55),(x+2,y-h*.95),(x-7*sc,y-h),(x-14*sc,y-h*.75),(x-6*sc,y-h*.7),(x-3*sc,y-h*.45),(x-9*sc,y)],fill=C('#2c68c4'),outline=C('#0c2458'))
            d.polygon([(x+16*sc,y),(x+8*sc,y-h*.5),(x,y-h*.75),(x+2,y-h*.4),(x,y)],fill=C('#58a8f0'))
            d.line([(x+10*sc,y-h*.6),(x+2,y-h*.92),(x-7*sc,y-h*.97),(x-13*sc,y-h*.76)],fill=C('#ffffff'),width=2)
            for i in range(5):
                d.point((x-14*sc-i*2+(t*3+i)%4,y-h*.75+(i*5)%9),fill=C('#d8f0ff'))
def lay_(v): return v
# ================= 2 Lac Long Quan
def spear(a,c,ang,k):
    butt=pol(c,ang,-22); neck=pol(c,ang,18)
    a.ln([butt,neck],RED[0],4); a.ln([butt,neck],RED[2],2)
    tip=pol(neck,ang,11)
    a.d.polygon([neck,pol(pol(neck,ang,3),ang+90,4),tip,pol(pol(neck,ang,3),ang-90,4)],fill=STEEL[2],outline=STEEL[0])
    p=pol(neck,ang,-3); a.d.polygon([p,pol(p,ang+140,7),pol(p,ang+200,6)],fill=RED[1])
hsrc=open('../v27/h.py').read()
hsrc=hsrc.split("body_layer=a.im; a.im=Image.new('RGBA',(64,64)); a.d=ImageDraw.Draw(a.im)")[1].split("    head=a.im; o=")[0]
import textwrap
ha=G['A'](); G['a']=ha; exec(textwrap.dedent(hsrc),G); ha.save('b_head')
HEAD=Image.open('b_head.png').convert('RGBA'); HEAD=HEAD.crop(HEAD.getbbox())
PATH=[(126,66),(122,40),(100,19),(76,24),(60,48),(38,55),(20,40),(-6,22),(-40,18),(-90,30)]
def cr(u):
    u=max(0,min(u,len(PATH)-1.001)); i=int(u); f=u-i
    p=[PATH[max(0,min(len(PATH)-1,i+j))] for j in (-1,0,1,2)]
    return tuple(.5*(2*p[1][c]+(-p[0][c]+p[2][c])*f+(2*p[0][c]-5*p[1][c]+4*p[2][c]-p[3][c])*f*f+(-p[0][c]+3*p[1][c]-3*p[2][c]+p[3][c])*f**3) for c in (0,1))
def headpos(t): return cr(keys(t,{14:(1.0,),15:(1.9,),16:(2.7,),17:(3.5,),18:(4.4,),19:(5.2,),20:(6.0,),21:(6.9,),22:(7.8,),23:(8.6,)})[0])
def headu(t): return keys(t,{14:(1.0,),15:(1.9,),16:(2.7,),17:(3.5,),18:(4.4,),19:(5.2,),20:(6.0,),21:(6.9,),22:(7.8,),23:(8.6,)})[0]
def dragon(s,hu,t,k):
    # than bam theo quy dao cua dau
    L=170 if k else 150; W=6.5 if k else 5.2
    pts=[]; u=hu; last=cr(u); dist=0; nxt=0
    while dist<L and u>0:
        u-=.02; q=cr(u); dist+=math.hypot(q[0]-last[0],q[1]-last[1]); last=q
        if dist>=nxt:
            wv=math.sin(dist*.11-t*1.5)*min(5,dist*.12)
            a_=cr(u+.05); tx,ty_=a_[0]-q[0],a_[1]-q[1]; n=math.hypot(tx,ty_) or 1
            nx,ny=-ty_/n,tx/n
            if ny>0: nx,ny=-nx,-ny
            pts.append((q[0]+nx*wv,q[1]+ny*wv,nx,ny,dist)); nxt+=2
    if len(pts)<6: return
    N=len(pts)
    rad=lambda i: W*(1 if i<N*.45 else max(.18,1-(i-N*.45)/(N*.55)))
    a=layer(); d=a.d
    def claw(i,side):
        x,y,nx,ny,_=pts[i]; r=rad(i)
        knee=(x-nx*(r+4)+side*3,y-ny*(r+4)); foot=(knee[0]-side*5,knee[1]+6)
        d.line([(x,y),knee,foot],fill=C('#0f7058'),width=4)
        for ox,oy in ((-4,2),(-1,4),(3,3)): d.line([foot,(foot[0]+ox,foot[1]+oy)],fill=C('#ffd848'),width=1)
    claw(int(N*.5),-1); claw(int(N*.18),1)
    # vay lua doc song lung
    for i in range(N-3,2,-4):
        x,y,nx,ny,_=pts[i]; r=rad(i); bx,by=x+nx*r*.7,y+ny*r*.7; tx,ty_=-ny,nx
        fl=math.sin(t*2+i)*1.5
        d.polygon([(bx-tx*3,by-ty_*3),(bx+nx*(r+2)+tx*(5+fl),by+ny*(r+2)+ty_*(5+fl)),(bx+tx*3,by+ty_*3)],fill=C('#f4601c'),outline=C('#a81c10'))
        d.line([(bx,by),(bx+nx*r*.7+tx*2,by+ny*r*.7+ty_*2)],fill=C('#ffd848'))
    # chum duoi
    x,y,nx,ny,_=pts[-1]; px_,py_=pts[-4][0],pts[-4][1]; ang=math.degrees(math.atan2(y-py_,x-px_))
    for off,ln,col in ((-40,11,'#f4601c'),(0,16,'#f4601c'),(40,11,'#f4601c'),(-14,10,'#ffd848'),(18,9,'#ffd848')):
        tip=pol((x,y),ang+off+8*math.sin(t*2+off),ln); d.polygon([pol((x,y),ang+90,3),tip,pol((x,y),ang-90,3)],fill=C(col))
    for i in range(N-1,-1,-1):
        x,y,nx,ny,_=pts[i]; r=rad(i); ell(d,x,y,r,r,fill=C('#0f7058'))
    for i in range(N-1,-1,-1):
        x,y,nx,ny,_=pts[i]; r=rad(i)
        if r>2:
            ell(d,x-nx*r*.5,y-ny*r*.5,r*.48,r*.48,fill=C('#f0a818'))
    for i in range(0,N,2):
        x,y,nx,ny,_=pts[i]; r=rad(i)
        if r>2.5:
            ell(d,x+nx*r*.35,y+ny*r*.35,r*.4,r*.4,fill=C('#34c494'))
            ell(d,x+nx*r*.2,y+ny*r*.2,r*.36,r*.36,fill=C('#0f7058'))
            d.point((x-nx*r*.5,y-ny*r*.5),fill=C('#ffe874'))
    stamp(s,a)
    hx,hy=pts[0][0],pts[0][1]
    h=HEAD if k else HEAD.resize((int(HEAD.width*.82),int(HEAD.height*.82)),Image.NEAREST)
    tilt=8*math.sin(t*1.1)
    h=h.rotate(tilt,Image.NEAREST,expand=True)
    big=Image.new('RGBA',(W_+160,H_+100)); q=cr(hu); big.paste(h,(int(q[0]-h.width/2)+80,int(q[1]-h.height/2)+50),h)
    s.alpha_composite(big.crop((80,50,80+W_,50+H_)))
    d=ImageDraw.Draw(s)
    # ngoc
    pq=cr(hu+.75); 
    if 14<=t<=20:
        ell(d,pq[0],pq[1]+6,4,4,fill=C('#e8fff4'),outline=C('#34c494')); star(d,(int(pq[0]),int(pq[1])+6),6+(t%2)*2,C('#fff4a0'))
def fx_llq(s,k,t):
    cx,ty=(30,24) if k==0 else (32,33)
    sx=11 if k==0 else 12
    tg=[(20,64),(40,62),(60,65)]
    d=ImageDraw.Draw(s)
    hx=headpos(t)[0] if t>=14 else 999
    for i,p in enumerate(tg):
        hit=(t in (13,14) and i==2) or (t>=16 and abs(hx-p[0])<18)
        creep(s,p[0],p[1],hit and t%2==1,-6 if hit and t>=15 else 0)
    if 14<=t<=22: dragon(s,headu(t),t,k)
    put(s,SP['llq',k],int(keys(t,{0:(0,),6:(0,),9:(3,),11:(-3,),15:(0,)})[0]),0)
    dx,dy=keys(t,{0:(sx-cx,6),5:(sx-cx,6),9:(6,-14) if k==0 else (2,-17),11:(-22,2),14:(-20,6),19:(sx-cx,6)})
    sh=S(cx-8,ty+2); hd=S(cx+dx,ty+dy)
    a=layer()
    if t<6 or t>=19: spear(a,S(sx,ty+6),-90,k)
    elif t<11: spear(a,hd,keys(t,{6:(-120,),8:(-165,),10:(-188,)})[0],k)
    arm(a,sh,hd,4+k,bow=5); stamp(s,a); d=ImageDraw.Draw(s)
    if 11<=t<=13:
        u=(t-10)/3; st=S(cx-22,ty+2); p=lerp(st,(60,62),u)
        a=layer(); spear(a,p,math.degrees(math.atan2(62-st[1],60-st[0])),k); 
        d.line([lerp(st,p,.3),p],fill=C('#e8fff4'),width=1); stamp(s,a); d=ImageDraw.Draw(s)
    if t in (13,14): star(d,(60,60),7+3*(t-13),C('#ffffff')); ring(s,60,66,6+6*(t-13),C('#6ce8b0'),230)
    d=ImageDraw.Draw(s)
    lit=9 if t<11 else (10 if t<22 else 0)
    for i in range(10):
        x=58+i*6; on=i<lit
        d.rectangle([x,3,x+3,6],fill=C('#ffd848' if i==9 and on else ('#6ce8b0' if on else '#1c3424')),outline=C('#0c1c10'))
    if 11<=t<=13: star(d,(113,4),6,C('#fff4a0'))
    if 14<=t<=22:
        if 16<=t<=21:
            for i in range(3):
                x=hx+6+i*16
                for dx,dy,rr in ((0,0,4),(5,-2,5),(10,0,3)): ell(d,x+dx,72+dy+(i%2),rr,rr*.6,fill=C('#c8fff0'),outline=C('#6ce8b0'))
        d=ImageDraw.Draw(s)
# ================= 3 Chu Dong Tu
def hat(a,x,y,w,h):
    d=a.d
    d.polygon([(x,y),(x+w/2,y+h),(x+w/2-3,y+h+2),(x-w/2+3,y+h+2),(x-w/2,y+h)],fill=C('#e8c45c'),outline=C('#6a4c10'))
    d.polygon([(x,y+2),(x-w/2+3,y+h),(x-w*.12,y+h)],fill=C('#fff4b8'))
    for f in (.38,.66,.9): d.line([(x-w*f/2,y+h*f),(x+w*f/2,y+h*f)],fill=C('#8a6a1c'))
def cstaff(a,hd,ang,k):
    butt=pol(hd,ang,-20); top=pol(hd,ang,[22,16][k])
    a.ln([butt,top],WOOD[0],4); a.ln([butt,top],WOOD[2],2)
    if k==0:
        c=pol(top,ang,3); ell(a.d,c[0],c[1],4,4,fill=C('#ffe874'),outline=C('#7a5200'))
    else:
        hat(a,top[0],top[1]-11,30,10)
        ell(a.d,top[0],top[1]-13,2,2,fill=C('#ffe874'),outline=C('#7a5200'))
    return (top[0],top[1]-(3 if k==0 else 8))
def fx_cdt(s,k,t):
    cx,ty=[28,27][k],[27,25][k]
    tg=[(24,64),(54,62)] if k==0 else [(18,64),(42,61),(64,66)]
    d=ImageDraw.Draw(s)
    for i,p in enumerate(tg):
        creep(s,p[0],p[1],t in (14,18) )
    put(s,SP['cdt',k],0,int(keys(t,{0:(0,),6:(0,),8:(-3,),10:(2,),13:(0,)})[0]))
    dx,dy,ang=keys(t,{0:(46-cx,5,-90),5:(46-cx,5,-90),8:(14,-2,-76),10:(13,10,-104),13:(13,10,-104),21:(46-cx,5,-90)})
    a=layer(); hd=S(cx+dx,ty+dy); top=cstaff(a,hd,ang,k); arm(a,S(cx+7,ty+2),hd,4,G['BLU']); stamp(s,a); d=ImageDraw.Draw(s)
    if 10<=t<=12:
        bx=int(pol(hd,ang,-20)[0]); star(d,(bx,68),5+3*(t-10),C('#fff4a0')); ring(s,bx,70,5+7*(t-10),C('#ffe874'),220); d=ImageDraw.Draw(s)
    if 10<=t<=19:
        for p in tg:
            y=keys(t,{10:(8,),14:(p[1]-18,),18:(p[1]-18,),20:(14,)})[0]
            lift=keys(t,{10:(0,),15:(0,),18:(6,),20:(14,)})[0]
            a=layer(); hat(a,p[0],y-lift,26+4*k,9+k); stamp(s,a); d=ImageDraw.Draw(s)
    if 14<=t<=21:
        for i,p in enumerate(tg):
            for j in range(3):
                u=((t-14)/7+j*.16)
                if 0<=u<=1:
                    q=arc((p[0],p[1]-12),top,u,16-i*3)
                    ell(d,q[0],q[1],2,2,fill=C('#fff4a0')); 
                    q2=arc((p[0],p[1]-12),top,max(0,u-.07),16-i*3); d.line([q2,q],fill=C('#ff8c9c'),width=2)
    for p in tg: hpbar(d,p[0],p[1]+10,1 if t<14 else .82,t==14)
    if 18<=t<=21: star(d,(int(top[0]),int(top[1])),3+(t-18)*2,C('#ffe874'))
# ================= 4 Mai An Tiem
def melon(a,x,y,r,rot=0):
    d=a.d; ell(d,x,y,r,r*.9,fill=C('#1e7c2c'),outline=C('#0c3818'))
    for i in (-1,0,1):
        off=i*r*.55+math.sin(rot)*2
        d.line([(x+off*.6,y-r*.75),(x+off,y),(x+off*.6,y+r*.75)],fill=C('#78d050'),width=1)
    d.point((x-r*.5,y-r*.5),fill=C('#ffffff'))
def fx_mat(s,k,t):
    cx,ty=[32,26][k],[24,23][k]
    tg=(34,63); d=ImageDraw.Draw(s)
    u=(t-13)/10 if 13<=t<=23 else 0
    mv=int(-26*math.sin(math.pi*u)) if u else 0
    for i,p in enumerate((tg,(16,65),(52,66))):
        hit=t in (13,14) or (t in (15,) and i==0)
        creep(s,p[0],p[1],hit,-2 if hit else 0)
    im=SP['mat',k]
    if mv:
        s.alpha_composite(im.crop((0,50,64,64)),(86,60))
        bob=1 if t%2 else 0
        lay=Image.new('RGBA',(W_,H_+16)); lay.alpha_composite(im.crop((0,0,64,52)),(86+mv,5+bob+8)); s.alpha_composite(lay.crop((0,8,W_,8+H_)))
        a=layer()
        for i in range(4): melon(a,86+mv+14+i*13,63+bob+(i%2),6+k*.5,t+i)
        a.ln([(86+mv+8,59+bob),(86+mv+60,59+bob)],C('#8a5c28'),2); stamp(s,a); d=ImageDraw.Draw(s)
        for i in range(4):
            x=86+mv+(58 if u<.5 else 6)+(1 if u<.5 else -1)*i*6
            ell(d,x,71+(i%2),3,2,fill=C('#c8e4ff'))
        ox,oy=86+mv,5+bob
    else:
        put(s,im,int(keys(t,{0:(0,),6:(0,),8:(3,),10:(-4,),13:(0,)})[0]),0); ox,oy=86,10
    rest=(48-cx,-4) if k==0 else (14,-8)
    dx,dy=keys(t,{0:rest,6:rest,9:(20,-10),10:(4,-22),11:(-6,-8),13:(-2,4),17:rest})
    hd=(ox+cx+dx,oy+ty+dy); r=[10,7][k]
    a=layer()
    if t<11 or t>=17:
        rr=r if t<17 else r*min(1,(t-16)/3)
        melon(a,hd[0]+1,hd[1]-rr+1,rr)
    arm(a,(ox+cx+7,oy+ty+2),hd,4,bow=2); stamp(s,a); d=ImageDraw.Draw(s)
    if 11<=t<=13:
        st=(86+cx-4,10+ty-18); p=arc(st,(tg[0],tg[1]-2),(t-10)/3,16)
        a=layer(); melon(a,p[0],p[1],8+k,t*2); stamp(s,a); d=ImageDraw.Draw(s)
    if 14<=t<=19:
        u2=(t-14)/6
        if t<=15: star(d,(tg[0],tg[1]-4),12+3*k,C('#ff9c98')); ring(s,tg[0],tg[1]+4,10+10*(t-14),C('#ff6c70'),230); d=ImageDraw.Draw(s)
        for i in range(6+3*k):
            an=185+i*(170/(5+3*k)); R=8+u2*26
            x,y=pol((tg[0],tg[1]-4),an,R); y+=u2*u2*26
            if i%3==0:
                d.pieslice([x-5,y-5,x+5,y+5],t*50+i*40,t*50+i*40+180,fill=C('#e0303c'),outline=C('#1e7c2c'))
            else:
                ell(d,x,y,2,2,fill=C('#e0303c')); 
            sx,sy=pol((tg[0],tg[1]-4),an+12,R*1.25); d.rectangle([sx,sy+u2*u2*20,sx+1,sy+u2*u2*20+1],fill=C('#140808'))
    if 17<=t<=22:
        for p in ((tg[0],72),(tg[0]-14,73),(tg[0]+15,72)): ell(d,p[0],p[1],8,2,fill=C('#b41c28'))
# ================= 5 Thach Sanh
def dan(a,x,y,k):
    d=a.d
    d.line([(x+4,y-4),(x+19,y-17)],fill=WOOD[0],width=5); d.line([(x+4,y-4),(x+19,y-17)],fill=WOOD[1],width=3)
    ell(d,x+21,y-19,3,3,fill=BRZ[2],outline=BRZ[0])
    r=8+k; ell(d,x,y,r,r,fill=C('#c8842c'),outline=C('#4c2c08')); ell(d,x,y,r-3,r-3,fill=C('#f0b848')); ell(d,x+1,y-1,2,2,fill=C('#2a1408'))
    d.line([(x-3,y+3),(x+19,y-18)],fill=C('#fff4d8'))
def note(d,x,y,col):
    ell(d,x,y+5,2.5,2,fill=col,outline=C('#10222c')); d.line([(x+2,y+5),(x+2,y-3),(x+6,y)],fill=col,width=1)
def fx_ts(s,k,t):
    cx,ty=[32,28][k],[24,23][k]
    d=ImageDraw.Draw(s)
    play=5<=t<=22
    walk=[(18,63),(42,66),(62,61)]
    for i,p in enumerate(walk):
        x=p[0]+min(t,8)*1.2+max(0,t-8)*.35
        slow=t>=9+i*-2+4
        if slow:
            ell(d,x,p[1]+8,10,3,outline=C('#8cd8ff'))
        creep(s,int(x),p[1]+(1 if slow else -(t+i)%2),False)
        d=ImageDraw.Draw(s)
        if slow:
            d.line([(x-5,p[1]-2),(x-1,p[1]-2)],fill=C('#240c10'),width=2); d.line([(x+1,p[1]-2),(x+5,p[1]-2)],fill=C('#240c10'),width=2)
            note(d,x+2*math.sin(t*.8+i),p[1]-18,C('#c8ff9c'))
    if play:
        if k==0:
            put(s,SP['tsb',0],0,(1 if t%4<2 else 0))
            a=layer(); bx,by=S(cx-2,ty+15); dan(a,bx,by,k)
            arm(a,S(cx-8,ty+2),(bx+13,by-12),5,bow=8)
            arm(a,S(cx+8,ty+2),(bx+(2 if t%4<2 else -4),by+(-3 if t%4<2 else 4)),5,bow=6)
            stamp(s,a); src_=(bx,by)
        else:
            put(s,SP['ts',1],0,(1 if t%4<2 else 0))
            a=layer(); hx,hy=S(45,ty+19); arm(a,(86+cx+8,10+ty+13),(hx+(1 if t%4<2 else -4),hy+(-3 if t%4<2 else 2)),3,bow=1); stamp(s,a); src_=S(50,43)
    else:
        put(s,SP['ts',k]); src_=S(cx,ty+12)
    d=ImageDraw.Draw(s)
    if play:
        for j in range(3):
            ph=((t-5)+j*5)%15
            if t-5>=j*5:
                r=6+ph*6
                lay=Image.new('RGBA',(W_,H_)); ImageDraw.Draw(lay).arc([src_[0]-r,src_[1]-r*.65,src_[0]+r,src_[1]+r*.65],130,240,fill=(200,255,156,max(60,255-ph*14)),width=2+k)
                s.alpha_composite(lay)
        d=ImageDraw.Draw(s)
        for j in range(3+k):
            u=((t-5)/11+j*.27)%1
            note(d,src_[0]-u*70,src_[1]-14-math.sin(u*6+j)*9-j*2,C(['#ffe874','#c8ff9c','#ffffff','#8cd8ff'][j]))
# ================= 6 Tao Quan
def fx_tao(s,k,t):
    cx,ty=22,[26,25][k]
    tg=[(54,61),(34,65),(15,61)]
    d=ImageDraw.Draw(s)
    for i,p in enumerate(tg):
        burning=t>=14
        if i==0 and t>=18:
            pass
        else:
            creep(s,p[0],p[1],t in (14,) or (t==19 and i>0),0); d=ImageDraw.Draw(s)
        if burning and not (i==0 and t>=18) and (i==0 or k or t>=14):
            g=.75 if t<19 or i==0 else 1
            flame(d,p[0],p[1]+3,(15+4*k)*g,(6+k)*g,t*1.5+i*2)
            flame(d,p[0]+6,p[1]+5,8*g,3,t*2+i)
    put(s,SP['tao',k],int(keys(t,{0:(0,),6:(0,),8:(2,),11:(-3,),15:(0,)})[0]),0)
    dx,dy,ang=keys(t,{0:(17,4,60),5:(17,4,60),8:(18,12,80),10:(8,-14,-80),11:(-6,-14,-140),13:(-12,0,-190),16:(-12,0,-190),21:(17,4,60)})
    hd=S(cx+dx,ty+dy); a=layer()
    end=pol(hd,ang,13); a.ln([pol(hd,ang,-4),end],IRON[0],4); a.ln([pol(hd,ang,-4),end],IRON[2],2)
    ell(a.d,end[0],end[1],5,4,fill=IRON[1],outline=IRON[0])
    if 7<=t<=10: ell(a.d,end[0],end[1]-2,4,3,fill=C('#ff8c1c'),outline=C('#b41c10'))
    arm(a,S(cx+7,ty+2),hd,4,ROBER); stamp(s,a); d=ImageDraw.Draw(s)
    if 11<=t<=13:
        st=S(cx-18,ty-2)
        for i,p in enumerate(tg if k else tg[:2]):
            for j,ec in enumerate((0,.13)):
                u=(t-10)/3.2-ec
                if u>0:
                    q=arc(st,(p[0]+j*5,p[1]),u,18+i*3)
                    q0=arc(st,(p[0]+j*5,p[1]),max(0,u-.14),18+i*3); d.line([q0,q],fill=C('#f4601c'),width=3)
                    ell(d,q[0],q[1],3,3,fill=C('#ffc830'),outline=C('#b41c10'))
    if 18<=t<=23:
        u=(t-18)/6; x,y=tg[0]
        r=8+u*(24+8*k)
        if t<=20:
            ell(d,x,y,r,r*.75,fill=C(['#fff4b0','#ffc830','#f4601c'][t-18]),outline=C('#b41c10'))
            ell(d,x,y,r*.55,r*.4,fill=C(['#ffffff','#fff4b0','#ffc830'][t-18]))
        else:
            for i in range(6):
                q=pol((x,y-u*10),i*60+20,r*.35); ell(d,q[0],q[1],11-u*6,8-u*4,fill=C('#8c7c78' if i%2 else '#6c5c58'))
        for i in range(8):
            q=pol((x,y),i*45+10,r+3); d.line([pol((x,y),i*45+10,r-4),q],fill=C('#ffc830'),width=2)
        if t in (18,19):
            for p in tg[1:]:
                for j in range(3):
                    q=arc((x,y),p,(t-17.5)/2-j*.15,10); ell(d,q[0],q[1],2,2,fill=C('#ff8c1c'))
# ================= 7 Chu Cuoi
def caxe(a,c,ang,k,arm_len=15):
    hx,hy=c; top=pol(c,ang,12); butt=pol(c,ang,-6)
    a.ln([butt,top],WOOD[0],4); a.ln([butt,top],WOOD[2],2)
    p=lambda f,s_: pol(pol(top,ang,f),ang-90,s_)
    a.d.polygon([p(-3,1),p(-7,9+2*k),p(0,12+2*k),p(5,9+2*k),p(2,1)],fill=STEEL[1],outline=STEEL[0])
    a.d.line([p(-5,9+2*k),p(0,11+2*k),p(4,9+2*k)],fill=STEEL[2])
def fx_cuoi(s,k,t):
    cx,ty=24,[27,26][k]
    tg=(36,62); d=ImageDraw.Draw(s)
    if t>=19:
        g=min(1,(t-18)/3)
        for r,al in ((26,60),(19,110),(13,200)):
            lay=Image.new('RGBA',(W_,H_)); ImageDraw.Draw(lay).ellipse([104-r*g,28-r*g,104+r*g,28+r*g],fill=(255,240,150,al)); s.alpha_composite(lay)
        d=ImageDraw.Draw(s)
    n=t//3 if t<21 else 7
    ph=t%3 if t<21 else None
    hit=t<21 and ph==2
    creep(s,*tg,hit,-2 if hit else 0); creep(s,14,65,False); d=ImageDraw.Draw(s)
    put(s,SP['cuoi',k],0,0)
    dx,dy,ang={0:(2,-8,-55),1:(-8,2,-170),2:(-9,6,-200),None:(-9,6,-92)}[ph]
    hd=S(cx-7+dx,ty+dy); a=layer()
    if ph==0 or ph is None: caxe(a,hd,ang if ph==0 else -95,k)
    arm(a,S(cx-7,ty+2),hd,4,bow=4); stamp(s,a); d=ImageDraw.Draw(s)
    if ph in (1,2):
        st=S(cx-16,ty-2); p=arc(st,(tg[0],tg[1]-4),.55 if ph==1 else 1,16)
        a=layer(); caxe(a,p,-60-ph*130-n*20,k); d.arc([p[0]-11,p[1]-11,p[0]+11,p[1]+11],-20+ph*90,110+ph*90,fill=C('#e8f0ff'),width=2); stamp(s,a); d=ImageDraw.Draw(s)
    if hit: star(d,(tg[0],tg[1]-8),6+k*2,C('#fff4a0'))
    used=min(7,n+(1 if ph in (1,2) else 0)) if t<21 else 0
    if 19<=t<=20: used=7
    for i in range(7):
        p=(62+i*11,6+(abs(i-3))*1.5)
        on=i>=used if t<21 else i<(t-20)*2.5
        q=[(p[0]-5,p[1]),(p[0],p[1]-4),(p[0]+5,p[1]),(p[0],p[1]+4)]
        d.polygon(q,fill=C('#6cc834' if on else '#2c3c28'),outline=C('#123c14'))
        if on: d.line([(p[0]-4,p[1]),(p[0]+4,p[1])],fill=C('#d8ff9c'))
ITEMS=[('Thủy Tinh','thuy',fx_thuy),('Lạc Long Quân','llq',fx_llq),('Chử Đồng Tử','cdt',fx_cdt),('Mai An Tiêm','mat',fx_mat),
       ('Thạch Sanh','ts',fx_ts),('Táo Quân','tao',fx_tao),('Chú Cuội','cuoi',fx_cuoi)]
os.chdir('../v29')
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
def render2(name,items,ck=(3,8,11,13,15,18,20,22)):
    frames=[]
    for t in range(24):
        page=Image.new('RGB',(2*480+12,len(items)*276),(34,27,20)); d=ImageDraw.Draw(page)
        for r,(title,key,fx) in enumerate(items):
            for k in (0,1):
                s=Image.new('RGBA',(W_,H_),(63,107,52,255)); fx(s,k,t)
                d.text((k*492+10,r*276+6),f'{title} · dạng {k+1}',font=F,fill=(255,211,90))
                page.paste(s.resize((480,240),0).convert('RGB'),(k*492,r*276+34))
        frames.append(page)
    frames[0].save(name+'.gif',save_all=True,append_images=frames[1:],duration=80,loop=0)
    for r,(title,key,fx) in enumerate(items):
        W=Image.new('RGB',(972*2,276*4))
        for i,t in enumerate(ck): W.paste(frames[t].crop((0,r*276,972,(r+1)*276)),((i%2)*972,(i//2)*276))
        W.resize((1458,828),0).save(f'ck_{key}.png')
import sys
if len(sys.argv)>1: render2('rong lac long quan',ITEMS[1:2],ck=(14,15,16,17,18,19,21,22))
else: render2('don danh 3',ITEMS[:4]); render2('don danh 4',ITEMS[4:])
