exec(open('../v29/b2.py').read().split("# ================= 1 Thuy Tinh")[0])
os.chdir('../v27')
jsrc=open('j.py').read().split("names=[('dg'")[0]
isrc=open('i.py').read().split("names=[('tao'")[0].replace("exec(open('g.py').read().split(\"names=[('thuy'\")[0])", open('g.py').read().split("names=[('thuy'")[0])
def between(s,a,b,new=''):
    i=s.index(a); j=s.index(b,i); return s[:i]+new+s[j:]
isrc=between(isrc,"    a.limb([(cx+7,ty+2),(cx+13,ty+5),(jx-6,jy+4)],4,SKY)","    a.limb([(cx-7,ty+2),(cx-13,ty+5),(cx-14,ty-3)],4,SKY)")
for x in ("a.limb([(cx-7,ty+2),(cx-13,ty+4),(cx-13,ty-4)],4,SILK); hand(a,cx-13,ty-5); coin(a,cx-13,ty-10)",
          "a.limb([(cx-7,ty+2),(cx-14,ty),(cx-17,ty-7)],4,SILK); hand(a,cx-17,ty-8)",
          "line(a,[(sx,ty-6),(sx+1,ty+10),(sx,52)],BARK[2],3); leaves(a,[(sx,ty-8),(sx+3,ty-11)],3)",
          "a.limb([(cx-8,ty+2),(cx-13,ty+9),(sx,ty+7)],5,SKIN); hand(a,sx,ty+7)"):
    assert x in isrc,x; isrc=isrc.replace(x,'pass')
jsrc=jsrc.replace("exec(open('i.py').read().split(\"names=[('tao'\")[0])",isrc)
jsrc=between(jsrc,"        a.limb([(cx+s*7,ty+3),(cx+s*13,ty+9),(ex,ey+2)],5,GHOST)","    if k:\n        wisp(a,cx-22","        pass\n")
for x in ("line(a,[(px_+w//2+2,py+2),(px_+5,py-11)],WOOD[2],2)","a.limb([(cx+5,ty+2),(cx+10,ty+7),(px_+5,py-9)],3,TU); hand(a,px_+6,py-9,FAIR)"):
    assert x in jsrc,x; jsrc=jsrc.replace(x,'pass')
J={}; exec(jsrc,J)
for k in (0,1):
    for n,fn in (('mua','mua'),('sung','sung'),('rung','rung'),('dg','dighe'),('sd','sodua'),('mt','matroi')):
        SP[n,k]=sprite(J,J[fn](k),f'{n}{k}')
SKY,SILK,TU,FAIR,GHOST,WISP,GOLD,BARK,WOOD=[J[n] for n in ('SKY','SILK','TU','FAIR','GHOST','WISP','GOLD','BARK','WOOD')]
def hand_(a,p,m): ell(a.d,p[0],p[1],2.5,2.5,fill=m[1],outline=m[0])
def arm2(a,sh,hd,w,m,hm=None,bow=4):
    a.limb([sh,((sh[0]+hd[0])/2,(sh[1]+hd[1])/2+bow),hd],w,m); hand_(a,hd,hm or SKIN)
def iv(t,K): return keys(t,{k:(v,) for k,v in K.items()})[0]
# ================= 1 Than Mua
def jug(a,x,y,ang):
    R_=lambda i,j: (x+i*math.cos(math.radians(ang))-j*math.sin(math.radians(ang)), y+i*math.sin(math.radians(ang))+j*math.cos(math.radians(ang)))
    a.d.polygon([R_(-8,-1),R_(-3,-8),R_(5,-7),R_(8,-1),R_(6,7),R_(-3,8),R_(-7,4)],fill=C('#3464c0'),outline=C('#14306a'))
    a.d.polygon([R_(-4,-6),R_(3,-5),R_(-1,-2),R_(-6,0)],fill=C('#8cc0ff'))
    a.d.line([R_(-1,-8),R_(1,8)],fill=C('#ffc018'),width=2)
    a.d.polygon([R_(-8,-3),R_(-12,-4),R_(-12,1),R_(-7,2)],fill=C('#3464c0'),outline=C('#14306a'))
    return R_(-12,-1)
def cloud(s,x,y,g,flash=False):
    if g<.15: return
    a=layer()
    for dx,dy,r in ((-9,2,6),(0,-2,8),(9,2,6),(1,4,7)):
        ell(a.d,x+dx*g,y+dy*g,r*g,r*g*.8,fill=C('#8ca4d0' if flash else '#50689c'))
    ell(a.d,x-2,y-3*g,5*g,3*g,fill=C('#c8d8f4' if flash else '#8ca4d0'))
    stamp(s,a)
def hail(d,x,y,r):
    d.polygon([(x,y-r-2),(x+r,y),(x,y+r),(x-r,y)],fill=C('#e8f8ff'),outline=C('#2848b0')); d.point((x-1,y-1),fill=C('#ffffff'))
def fx_mua(s,k,t):
    cx,ty=24,[25,24][k]
    tg=[(20,63),(44,66),(66,61)]
    d=ImageDraw.Draw(s)
    for i,p in enumerate(tg):
        hit=12<=t<=20 and (t+i*2)%3==0
        creep(s,p[0],p[1]+(2 if hit else 0),hit); d=ImageDraw.Draw(s)
        if 14<=t<=22:
            for j in range(3+k):
                qx=p[0]-9+j*6; ell(d,qx,p[1]+9+(j%2),2,1.5,fill=C('#c8e8ff'),outline=C('#3464c0'))
    put(s,SP['mua',k],0,int(iv(t,{0:0,5:0,7:1,9:-2,13:0})))
    jx,jy,ang=keys(t,{0:(45,19,0),5:(45,19,0),7:(47,21,-20),9:(41,18,40),15:(41,18,40),20:(45,19,0)})
    hd=S(jx-6,jy+5); a=layer(); mouth=jug(a,*S(jx,jy),ang); arm2(a,S(cx+7,ty+2),hd,4,SKY); stamp(s,a); d=ImageDraw.Draw(s)
    if 8<=t<=12:
        top=(mouth[0]-18,max(8,mouth[1]-9))
        pts=[arc(mouth,top,i/10,8) for i in range(int(min(1,(t-7)/3)*10)+1)]
        if len(pts)>1: d.line(pts,fill=C('#1c4c8c'),width=5); d.line(pts,fill=C('#8cd0ff'),width=3); d.line(pts,fill=C('#ffffff'),width=1)
    if 9<=t<=22:
        g=min(1,(t-8)/3)*(1 if t<21 else (23-t)/3)
        for i,p in enumerate(tg):
            start=(86,14); u=min(1,(t-9)/3)
            q=lerp(start,(p[0],24+(i%2)*3),u)
            cloud(s,q[0],q[1],g*(1.05 if k else .9),12<=t<=19 and (t+i)%4==0)
        d=ImageDraw.Draw(s)
    if 12<=t<=20:
        for i,p in enumerate(tg):
            for j in range(2+k):
                ph=((t-12)+i+j*2)%4
                x=p[0]-7+j*6; y=34+ph*8+(j*3)%5
                d.line([(x+3,y-9),(x+1,y-4)],fill=C('#8cd0ff'))
                if y<p[1]-6: hail(d,x,y,2+k)
                else:
                    for dx in (-5,5): d.line([(x,p[1]-8),(x+dx,p[1]-12)],fill=C('#e8f8ff'),width=1)
# ================= 2 Thach Sung
def ingot(a,x,y,k,rot=0):
    c,sn=math.cos(rot),math.sin(rot); q=1+.25*k
    R_=lambda i,j:(x+(i*c-j*sn)*q,y+(i*sn+j*c)*q)
    a.d.polygon([R_(-7,-3),R_(-4,0),R_(4,0),R_(7,-3),R_(5,4),R_(-5,4)],fill=C('#ffc018'),outline=C('#8a4c00'))
    a.d.polygon([R_(-3,0),R_(-2,-3),R_(2,-3),R_(3,0)],fill=C('#fff49c'),outline=C('#8a4c00'))
def coin_(d,x,y,ph):
    w=max(1,abs(math.cos(ph))*3.5)
    d.ellipse([x-w,y-3.5,x+w,y+3.5],fill=C('#ffc018'),outline=C('#8a4c00')); d.line([(x,y-1),(x,y+1)],fill=C('#fff49c'))
def fx_sung(s,k,t):
    cx,ty=[22,30][k],[25,21][k]
    tg=(34,63); d=ImageDraw.Draw(s)
    if t<14 : creep(s,*tg)
    elif t==14: creep(s,*tg,True,2)
    creep(s,14,66,False); d=ImageDraw.Draw(s)
    put(s,SP['sung',k],int(iv(t,{0:0,6:0,9:3,11:-3,15:0})),0)
    rest=(cx-13,ty-5) if k==0 else (cx-17,ty-8)
    hx,hy=keys(t,{0:rest,6:rest,9:(cx-4,ty-16),11:(cx-19,ty+2),13:(cx-19,ty+6),19:rest})
    a=layer(); hd=S(hx,hy)
    if t<11 or t>=19: ingot(a,hd[0],hd[1]-7,k)
    arm2(a,S(cx-7,ty+2),hd,4,SILK); stamp(s,a); d=ImageDraw.Draw(s)
    if 11<=t<=13:
        st=S(cx-20,ty-6); p=arc(st,(tg[0],tg[1]-6),(t-10)/3,14)
        a=layer(); ingot(a,p[0],p[1],k+1,t*2.2); stamp(s,a); d=ImageDraw.Draw(s)
        star(d,(int(p[0])+9,int(p[1])-4),4,C('#fff49c'))
    if t==14: star(d,(tg[0],tg[1]-5),13+3*k,C('#ffd848')); ring(s,tg[0],tg[1]+4,14,C('#fff49c'),240); d=ImageDraw.Draw(s)
    if 15<=t<=22:
        jar=(86+48,10+40) if k==0 else (86+10,10+44)
        if t<=17:
            for i in range(3): ell(d,tg[0]-8+i*8,tg[1]-(t-15)*3,6-(t-15),5-(t-15),fill=C('#8c7c78'))
        n=9+4*k
        for i in range(n):
            u=(t-15)/6-(i%5)*.07
            if u<0: continue
            burst=pol((tg[0],tg[1]-6),190+i*(160/(n-1)),18+(i%3)*4)
            if u<.35: p=lerp((tg[0],tg[1]-4),burst,u/.35)
            else:
                v=min(1,(u-.35)/.65); p=arc(burst,jar,v,14)
                if v>=1: continue
            coin_(d,p[0],p[1],t*1.6+i)
        if t>=19:
            star(d,jar,3+(t%2)*3,C('#fff49c'))
        d.text((tg[0]-14,tg[1]-36-(t-15)),'+50%',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',9),fill=C('#fff49c'),stroke_width=1,stroke_fill=C('#3a2000'))
# ================= 3 Than Rung
def root(d,x,y,H,lean,w=5):
    if H<3: return
    pts=[(x+lean*math.sin(i/10*2.6)*7,y-H*i/10) for i in range(11)]
    for i in range(10): d.line([pts[i],pts[i+1]],fill=C('#2c1808'),width=max(1,int(w*(1-i/12)))+2)
    for i in range(10): d.line([pts[i],pts[i+1]],fill=C('#9c7038' if i%3==0 else '#62401c'),width=max(1,int(w*(1-i/12))))
    tx,ty_=pts[-1]; d.ellipse([tx-3,ty_-2,tx+1,ty_+1],fill=C('#74c44c'),outline=C('#123c14'))
def fx_rung(s,k,t):
    cx,ty=[30,19][k],[25,24][k]
    sx=cx-14
    tg=[(20,61),(40,64),(60,61)]
    d=ImageDraw.Draw(s)
    front=96-(t-10)*15 if t>=10 else 999
    for i,p in enumerate(tg):
        caught=front<p[0] and t<23
        creep(s,p[0],p[1],caught and t%4==0); d=ImageDraw.Draw(s)
        if caught:
            for dy,col in ((3,'#62401c'),(7,'#2c1808')):
                d.arc([p[0]-9,p[1]-6+dy-3,p[0]+9,p[1]+dy+1],10,170,fill=C('#2c1808'),width=4)
                d.arc([p[0]-9,p[1]-6+dy-3,p[0]+9,p[1]+dy+1],10,170,fill=C('#9c7038'),width=2)
            u=(t*2+i*3)%8/8
            q=(p[0]+math.sin(u*6)*3,p[1]-8-u*16); ell(d,q[0],q[1],2,2,fill=C('#ff5c6c'),outline=C('#5c0a14'))
    put(s,SP['rung',k],0,int(iv(t,{0:0,6:0,9:-3,11:3,14:0})))
    hx,hy=keys(t,{0:(sx,ty+7),6:(sx,ty+7),9:(sx-1,ty-4),11:(sx-4,ty+12),14:(sx-4,ty+12),20:(sx,ty+7)})
    a=layer(); hd=S(hx,hy)
    top=(hd[0]+(-1 if t<11 else -5),hd[1]-15); bot=(hd[0]+(1 if t<11 else 2),min(73,hd[1]+(52-ty-7)))
    a.ln([top,bot],BARK[0],5); a.ln([top,bot],BARK[2],3)
    for dx,dy in ((0,-3),(4,-6),(-3,-7)): ell(a.d,top[0]+dx,top[1]+dy,3,2.5,fill=C('#74c44c'),outline=C('#123c14'))
    arm2(a,S(cx-8,ty+2),hd,5,J['R']('#5a2c1c','#a8603c','#d8906c') if 'R' in J else SKIN); stamp(s,a); d=ImageDraw.Draw(s)
    if t in (11,12): star(d,(int(bot[0]),int(bot[1])),7+3*(t-11),C('#b4f070')); ring(s,int(bot[0]),int(bot[1]),8+8*(t-11),C('#b4f070'),220); d=ImageDraw.Draw(s)
    if k and 8<=t<=15:
        mx,my=S(47,38)
        a=layer(); ell(a.d,mx,my+2,5,4+(t%2),fill=C('#5c0a14'))
        for dx in (-3,2): a.d.polygon([(mx+dx,my-2),(mx+dx+2,my-2),(mx+dx+1,my+1)],fill=C('#ffffff')); a.d.polygon([(mx+dx,my+6),(mx+dx+2,my+6),(mx+dx+1,my+3)],fill=C('#ffffff'))
        stamp(s,a); d=ImageDraw.Draw(s)
        for j in range(3):
            r=10+((t-8)*6+j*10)%30
            d.arc([mx-r,my-r*.8,mx+r,my+r*.8],140,220,fill=C('#ffe874'),width=2)
    if 11<=t<=22:
        fade=1 if t<20 else (23-t)/3
        for i in range(8+3*k):
            x=94-i*(11 if k==0 else 8)
            if x<front: continue
            age=(x-front)/15
            H=(22+6*k)*min(1,age+.35)*(1 if age<2 else max(.35,1-(age-2)*.35))*fade
            root(d,x,73+(i%2),H,1 if i%2 else -1,5+k)
        if t<=17:
            for i in range(5): ell(d,front+i*5-6,71+(i%3),4,2.5,fill=C('#a88458'),outline=C('#62401c'))
# ================= 4 Mu di ghe
def fx_dg(s,k,t):
    cx,ty=22,[27,26][k]
    px_,py=[38,35][k],[40,37][k]; w=[19,26][k]
    tg=[(20,63),(42,66),(63,61)]
    d=ImageDraw.Draw(s)
    if t>=14:
        u=min(1,(t-13)/3)*(1 if t<22 else (24-t)/3)
        for x,y,rx in ((42,71,36+6*k),(30,69,18),(58,70,16)):
            ell(d,x,y,rx*u,rx*.2*u,fill=C('#4c2478'))
        for x,y,rx in ((40,70,24),(56,69,10),(24,70,11)):
            ell(d,x,y,rx*u,rx*.16*u,fill=C('#8450b8'))
        for i in range(6):
            bx=14+i*11; by=70-((t+i*2)%5)*2
            if u>.5: ell(d,bx,by,2,2,outline=C('#c4ff70'))
    for i,p in enumerate(tg):
        creep(s,p[0],p[1],t==14); d=ImageDraw.Draw(s)
        if 15<=t<=23:
            x,y=p[0],p[1]-18-(t%2)
            ell(d,x,y,6,6,fill=C('#200c34'),outline=C('#c4ff70'))
            d.ellipse([x-3,y-3,x+3,y+1],fill=C('#c4ff70')); d.rectangle([x-2,y+1,x+2,y+3],fill=C('#c4ff70'))
            for ex in (-2,1): d.rectangle([x+ex,y-2,x+ex+1,y-1],fill=C('#200c34'))
    put(s,SP['dg',k],int(iv(t,{0:0,8:0,10:2,12:-2,15:0})),0)
    rim=S(px_+w//2,py)
    if t<8:
        an=t*math.pi/2; hx,hy=px_+5+3*math.cos(an),py-9+1.5*math.sin(an); tip=(px_+w//2+4*math.cos(an),py+1+math.sin(an))
    else:
        hx,hy,tx_,ty2=keys(t,{8:(px_+5,py-9,px_+w//2,py+1),10:(px_+6,py-14,px_+w//2+2,py-2),12:(cx-8,ty-6,cx-20,ty-12),14:(cx-10,ty+4,cx-24,ty+6),19:(px_+5,py-9,px_+w//2,py+1)}); tip=(tx_,ty2)
    a=layer(); hd=S(hx,hy); tp=S(*tip)
    a.ln([hd,tp],WOOD[0],4); a.ln([hd,tp],WOOD[2],2); ell(a.d,tp[0],tp[1],3.5,2.5,fill=WOOD[1],outline=WOOD[0])
    arm2(a,S(cx+5,ty+2),hd,3,TU,FAIR); stamp(s,a); d=ImageDraw.Draw(s)
    for i in range(5):
        by=rim[1]-2-((t*2+i*5)%14); bx=rim[0]-7+i*4
        ell(d,bx,by,1.5,1.5,fill=C('#c4ff70'),outline=C('#0e4a14'))
    if 11<=t<=14:
        st=S(cx-18,ty-10)
        for j in range(7+3*k):
            u=(t-10)/3.6-j*.045
            if u<=0: continue
            q=arc(st,(34-j*1.5+(j%3)*8,67),min(1,u),20+(j%3)*4); r=5-j*.35
            ell(d,q[0],q[1],max(1.5,r),max(1.5,r),fill=C('#8450b8' if j%2 else '#3cb028'),outline=C('#200c34'))
# ================= 5 So Dua
def note(d,x,y,col):
    ell(d,x,y+5,2.5,2,fill=col,outline=C('#10222c')); d.line([(x+2,y+5),(x+2,y-3),(x+6,y)],fill=col,width=1)
def nut(a,x,y,r,rot):
    ell(a.d,x,y,r,r,fill=C('#6c3814'),outline=C('#2e1406'))
    ell(a.d,x-r*.3,y-r*.3,r*.4,r*.35,fill=C('#b06c2c'))
    for i in range(3):
        p=pol((x,y),math.degrees(rot)+i*120,r*.55); ell(a.d,p[0],p[1],max(1,r*.14),max(1,r*.14),fill=C('#2e1406'))
def fx_sd(s,k,t):
    d=ImageDraw.Draw(s)
    tg=[(64,62),(40,65),(16,62)]
    u=(t-8)/11 if 8<=t<=19 else None
    nx=88-u*78 if u is not None else 999
    for i,p in enumerate(tg):
        dt=(p[0]-nx)
        hit=u is not None and 0<=dt<18
        creep(s,p[0],p[1],hit and t%2==0,-(3+i*3) if hit else 0); d=ImageDraw.Draw(s)
        if dt>=0 and t<=22:
            txt=['x1','x2','x3'][i]
            d.text((p[0]-6,p[1]-24-min(6,dt/6)),txt,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',8+i*2),
                   fill=C(['#ffffff','#ffd848','#ff7c30'][i]),stroke_width=1,stroke_fill=C('#240c10'))
    bob=[0,0,-1,-1,-2,-1,0,1][t%8]
    put(s,SP['sd',k],0,bob)
    for j in range(3):
        v=((t+j*5)%15)/15
        src_=S(58,34 if k==0 else 18)
        note(d,src_[0]-v*30,src_[1]-6-math.sin(v*5+j)*7-v*10,C(['#ffe874','#c8ff9c','#ffffff'][j]))
    if u is not None:
        x=nx; r=5+u*(7+3*k); y=72-r-abs(math.sin(u*9))*4*(1-u)
        if u>.25:
            g=(u-.25)/.75
            for j in range(3):
                flame(d,x+r*.7+j*6*(.5+g),y+r*.6-j,(10+12*g+4*k)*(1-j*.22),(4+4*g)*(1-j*.2),t*2+j)
        a=layer(); nut(a,x,y,r,-u*20); stamp(s,a); d=ImageDraw.Draw(s)
        for j in range(3): ell(d,x+r+3+j*5,71+(j%2),3-j*.6,2-j*.4,fill=C('#c8b48c'))
    if t in (19,20):
        star(d,(12,62),12+4*k+(t-19)*3,C('#ffd848')); ring(s,14,68,14+(t-19)*10,C('#ff7c30'),230); d=ImageDraw.Draw(s)
# ================= 6 Ma Troi
def flick(d,x,y,r,t,ph):
    for sc,col in ((1,'#0a6a6c'),(.7,'#30d8c0'),(.38,'#d8fff4')):
        q=r*sc; lean=math.sin(t*1.8+ph)*q*.6
        d.polygon([(x-q,y),(x-q*.6,y-q),(x+lean,y-q*2.4),(x+q*.7,y-q),(x+q,y),(x+q*.6,y+q*.8),(x-q*.6,y+q*.8)],fill=C(col))
def fx_mt(s,k,t):
    cx,ty=32,[24,21][k]
    tg=[(22,62),(46,65),(66,60)]
    d=ImageDraw.Draw(s)
    if t>=13:
        g=min(1,(t-12)/3)*(1 if t<22 else (24-t)/3)
        ell(d,44,71,(40+5*k)*g,7*g,fill=C('#103c48'))
        ell(d,44,70,30*g,4*g,fill=C('#1c6068'))
    for i,p in enumerate(tg):
        creep(s,p[0],p[1],t==13); d=ImageDraw.Draw(s)
        if t<15:
            d.pieslice([p[0]-8,p[1]-9,p[0]+8,p[1]+5],180,360,fill=C('#aab4cc'),outline=C('#262a3c')); d.line([(p[0]-7,p[1]-2),(p[0]+7,p[1]-2)],fill=C('#5c6484'),width=2)
        elif t<18:
            d.pieslice([p[0]-8,p[1]-9,p[0]+8,p[1]+5],180,360,fill=C('#a8642c'),outline=C('#4c2408'))
            for ex,ey in ((-4,-5),(2,-7),(4,-3)): d.point((p[0]+ex,p[1]+ey),fill=C('#5c8c5c'))
        elif t<=22:
            v=(t-18)/5
            for j,(dx,dy) in enumerate(((-9,-6),(0,-11),(9,-5))):
                x=p[0]+dx*(1+v); y=p[1]+dy+v*v*22
                d.polygon([(x-3,y),(x+1,y-3),(x+3,y+1),(x-1,y+2)],fill=C('#a8642c'),outline=C('#4c2408'))
    if t>=14 and t<23:
        g=1 if t<21 else (23-t)/3
        for i,x in enumerate((8,34,56,80)+((20,68) if k else ())):
            flick(d,x,70+(i%2),(4.5+k*.8)*g,t,i)
        for i,p in enumerate(tg): flick(d,p[0]+7,p[1]-2,3.5*g,t,i+3)
    bob=int(round(math.sin(t/24*4*math.pi)*2)) 
    put(s,SP['mt',k],int(iv(t,{0:0,7:0,9:2,11:-3,15:0})),bob-1)
    a=layer(); hands=[]
    for sd in (-1,1):
        rest=(cx+sd*17,ty+[6,0][k])
        ex,ey=keys(t,{0:rest,6:rest,9:(cx+sd*15,ty-9),11:(cx-18+sd*4,ty+8+sd*4),14:(cx-18+sd*4,ty+10+sd*4),20:rest})
        hd=S(ex,ey+bob); sh=S(cx+sd*7,ty+3+bob)
        a.limb([sh,((sh[0]+hd[0])/2+sd*2,(sh[1]+hd[1])/2+5),hd],5,GHOST)
        for dx in (-2,0,2): a.ln([hd,(hd[0]+dx+sd,hd[1]-4)],J['WH'][1] if 'WH' in J else WH[1])
        hands.append(hd)
    stamp(s,a); d=ImageDraw.Draw(s)
    for i,hd in enumerate(hands):
        if t<11 or t>=17: flick(d,hd[0],hd[1]-9,4+k,t,i)
    if 11<=t<=13:
        for i,p in enumerate(tg):
            st=S(cx-22,ty+6); v=(t-10)/3
            q=arc(st,(p[0],p[1]-4),v,14-i*4)
            for j in (2,1):
                q0=arc(st,(p[0],p[1]-4),max(0,v-j*.12),14-i*4); ell(d,q0[0],q0[1],3-j,3-j,fill=C('#30d8c0'))
            flick(d,q[0],q[1],4.5+k,t,i)
    if t==13:
        for p in tg: star(d,(p[0],p[1]-2),9,C('#d8fff4'))
ITEMS=[('Thần Mưa','mua',fx_mua),('Thạch Sùng','sung',fx_sung),('Thần Rừng','rung',fx_rung),
       ('Mụ Dì Ghẻ','dg',fx_dg),('Sọ Dừa','sd',fx_sd),('Ma Trơi','mt',fx_mt)]
os.chdir('../v30')
b2=open('../v29/b2.py').read()
exec(b2[b2.index("F=ImageFont.truetype('/usr/share"):b2.index("import sys\nif len")])
render2('don danh 5',ITEMS[:3],ck=(3,9,11,13,15,17,19,21)); render2('don danh 6',ITEMS[3:],ck=(3,9,11,13,15,17,19,21))
