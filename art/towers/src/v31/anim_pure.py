import math,sys
from PIL import Image,ImageDraw,ImageFont
src=open('five.py').read()
exec(src[:src.index('# ---- hieu ung')])          # load, pose, paint, mau, arc, star, ring, sparks
exec(src[src.index('def crescent'):src.index('def fx_dark')])
exec(src[src.index('def flames'):src.index('def fx_fire')])
exec(src[src.index('def leaf'):src.index('def fx_wood')])
exec(src[src.index('def creep'):src.index('def frame')])
exec(src[src.index("EA=["):src.index('def noise')])
S='../../sprites/single/'
WT=[C('#0c3a6a'),C('#1c78c8'),C('#48c0f0'),C('#aaeaff')]
GO=[C('#7a4a08'),C('#c8820c'),C('#ffcc34'),C('#fff08c')]
def layer(): return Image.new('RGBA',(W_,H_))
def put(s,l): s.alpha_composite(l)
def grow(t,a=8,b=12,c=21,e=23):   # 0..1 xuat hien roi tan
    if t<a or t>e: return 0
    if t<b: return (t-a+1)/(b-a+1)
    if t<=c: return 1
    return max(0,1-(t-c)/(e-c+1))
def roar(d,p,t,col):
    if 10<=t<=13:
        for i in range(2):
            r=3+(t-10)*3+i*4; d.arc([p[0]-r,p[1]-r,p[0]+r,p[1]+r],140,220,fill=col,width=1)
# ---- VOI: mat trong dong + chim Lac + cot sang
def back_voi(s,t,c):
    g=grow(t)
    if not g: return
    l=layer(); d=ImageDraw.Draw(l); x,y=c; R=35*g; a=int(235*g)
    d.ellipse([x-R,y-R,x+R,y+R],fill=(138,90,24,int(150*g)),outline=(255,204,52,a),width=2)
    for k in (.8,.5): d.ellipse([x-R*k,y-R*k,x+R*k,y+R*k],outline=(255,226,122,a))
    for i in range(14):
        an=i*math.pi/7+t*.12
        d.polygon([(x+R*.5*math.cos(an),y+R*.5*math.sin(an)),(x+R*.25*math.cos(an-.22),y+R*.25*math.sin(an-.22)),(x+R*.25*math.cos(an+.22),y+R*.25*math.sin(an+.22))],fill=(255,204,52,a))
    for i in range(6):
        an=i*math.pi/3-t*.2; bx,by=x+R*.93*math.cos(an),y+R*.93*math.sin(an); tx,ty=-math.sin(an),math.cos(an)
        d.line([(bx-tx*4-math.cos(an)*3,by-ty*4-math.sin(an)*3),(bx,by),(bx-tx*4+math.cos(an)*3,by-ty*4+math.sin(an)*3)],fill=(255,244,190,a))
        d.line([(bx,by),(bx+tx*4,by+ty*4)],fill=(255,244,190,a))
    put(s,l)
def front_voi(s,t,m0,tg):
    d=ImageDraw.Draw(s)
    if 11<=t<=13: star(d,m0,(t-9)*2,LT[1]); d.line([m0,(m0[0],0)],fill=LT[2],width=1)
    if 14<=t<=21:
        w={14:2,15:6,16:12,17:16,18:14,19:10,20:6,21:2}[t]; gy=tg[1]+6
        for col,k in ((LT[0],1),(LT[1],.75),(LT[2],.5),(LT[3],.22)):
            hw=max(0,w*k/2); d.rectangle([tg[0]-hw,0,tg[0]+hw,gy],fill=col)
        ring(s,tg[0],gy,w*.9+4,LT[2],230); ring(s,tg[0],gy,w*1.4+6,LT[1],170)
    if 17<=t<=23:
        u=(t-17)/7; sparks(d,tg[0],tg[1],u,14,18,LT,8)
        if u<.5: star(d,tg,int(11-u*12),LT[1])
# ---- CU: trang ram + luoi trang + may cuon
def puff(d,x,y,r,col):
    for dx,dy,k in ((0,0,1),(-1,.35,.7),(1,.35,.7),(.5,-.45,.6)): d.ellipse([x+dx*r-r*k,y+dy*r-r*k*.7,x+dx*r+r*k,y+dy*r+r*k*.7],fill=col)
def back_cu(s,t,c):
    g=grow(t,6,11,20,23)
    if not g: return
    l=layer(); d=ImageDraw.Draw(l); x,y=c[0],c[1]-6; R=28*g+2
    d.ellipse([x-R-3,y-R-3,x+R+3,y+R+3],fill=(255,240,180,int(70*g)))
    d.ellipse([x-R,y-R,x+R,y+R],fill=(255,240,168,int(240*g)),outline=(232,196,90,int(240*g)),width=2)
    for i,(dx,dy) in enumerate(((-30,-6),(28,8),(-24,18),(22,-18))):
        cx=x+dx+math.sin(t*.4+i)*3; cy=y+dy
        puff(d,cx,cy,7*g,(132,84,208,int(220*g))); d.arc([cx-6,cy-4,cx+2,cy+4],30,300,fill=(224,200,255,int(230*g)))
    put(s,l)
def front_cu(s,t,m0,tg):
    d=ImageDraw.Draw(s)
    if 10<=t<=12: r=(t-8)*2; m,md=mask(); circ(md,m0,r); paint(s,m,DK)
    if 13<=t<=18:
        u=(t-12)/6.5
        for lag,r in ((.22,5),(.11,7),(0,11)):
            v=u-lag
            if v>0: crescent(s,arc(m0,tg,v,16),r,t*2.1+lag*8)
    if 18<=t<=23:
        u=(t-18)/6; l=layer(); ld=ImageDraw.Draw(l)
        for i in range(7):
            an=i*math.pi*2/7+t*.9; R=16*(1-u*.75)
            puff(ld,tg[0]+R*math.cos(an),tg[1]+R*.6*math.sin(an),5.5,(60,30,110,235) if i%2 else (132,84,208,235))
        put(s,l); d=ImageDraw.Draw(s)
        for i in range(3):
            rr=20*(1-u*.6)+i*3; a0=t*60+i*120; d.arc([tg[0]-rr,tg[1]-rr*.7,tg[0]+rr,tg[1]+rr*.7],a0,a0+130,fill=DK[3],width=1)
        if u>.6: sparks(d,tg[0],tg[1],(u-.6)*2.4,10,14,DK,3)
# ---- NGHE: dao lua vang + gam + day la vang quan siet
def back_nghe(s,t,c):
    g=grow(t,6,11,20,23)
    if not g: return
    x,y=c
    for sc,col in ((1,GO[1]),(.72,GO[2]),(.45,GO[3])):
        m,md=mask()
        for i in range(13):
            an=math.pi*(.8+i*1.4/12); r=(37+(5 if (i+t//2)%2 else 0))*g*(.55+.45*sc)
            md.polygon([(x+16*math.cos(an-.3),y+4+16*math.sin(an-.3)),(x+r*math.cos(an+.06*math.sin(t+i)),y+4+r*math.sin(an)),(x+16*math.cos(an+.3),y+4+16*math.sin(an+.3))],fill=255)
        md.ellipse([x-17*sc,y+4-17*sc,x+17*sc,y+4+17*sc],fill=255)
        s.paste(col,(0,0),m)
def front_nghe(s,t,m0,tg):
    d=ImageDraw.Draw(s); roar(d,(m0[0]-2,m0[1]),t,GO[3])
    if 13<=t<=21:
        u=min(1,(t-12)/4); R=19 if t<18 else max(9,19-(t-17)*5)
        n=int(44*u)
        pts=[(tg[0]+(R-i*.08)*math.cos(i*.34+t*.5),tg[1]+6-i*.3+R*.38*math.sin(i*.34+t*.5)) for i in range(n+1)]
        if len(pts)>1:
            d.line(pts,fill=GO[0],width=4); d.line(pts,fill=GO[2],width=2)
            for i in range(3,len(pts),6): leaf(s,pts[i],i*.7+t*.3,3.6)
            d=ImageDraw.Draw(s)
        if t<17:
            whip(s,(m0[0]-4,tg[1]+10),(tg[0]+R,tg[1]+6),((m0[0]+tg[0])/2,tg[1]+22-(t-13)*2),False)
    if 20<=t<=23:
        u=(t-20)/4; star(d,tg,int(12-u*9),GO[3])
        for i in range(12):
            an=i*math.pi/6; R=9+u*18; leaf(s,(tg[0]+R*math.cos(an),tg[1]+R*.75*math.sin(an)+u*u*8),an+t,3)
        ring(s,tg[0],tg[1]+6,10+u*18,GO[3],int(230*(1-u)))
# ---- CA CHEP: rong nuoc + song lan
def back_ca(s,t,c):
    g=grow(t,8,12,19,23)
    if not g: return
    for i in range(3):
        ring(s,c[0],c[1]+30,(22+i*9)*g+((t+i*3)%6),WT[2],int(220*g))
    d=ImageDraw.Draw(s)
    for i in range(10):
        x=c[0]-34+i*7.5; y=c[1]+28-((t*5+i*13)%44)*g; d.line([(x,y),(x,y+3)],fill=WT[2])
def front_ca(s,t,m0,tg,pearl):
    d=ImageDraw.Draw(s)
    if 9<=t<=13: star(d,pearl,int((t-8)*1.6),GO[3]); ring(s,pearl[0],pearl[1],(t-8)*2.2,WT[3],220)
    if 13<=t<=18:
        L=min(1,(t-12)/4); tail=max(0,(t-16)/3)
        def pos(v): return (m0[0]+(tg[0]-m0[0])*v, m0[1]+(tg[1]-m0[1])*v+math.sin(v*8.5-t*.9)*9*math.sin(min(1,v*1.4)*math.pi*.8))
        m,md=mask()
        for j in range(100):
            v=j/99
            if tail<=v<=L: circ(md,pos(v),2.2+2.6*v)
        paint(s,m,WT); d=ImageDraw.Draw(s)
        for j in range(4,96,8):
            v=j/99
            if tail<v<L-.08:
                x,y=pos(v); r=2.2+2.6*v; d.polygon([(x-2,y-r),(x+2,y-r-4),(x+3,y-r)],fill=WT[2],outline=WT[0]); d.arc([x-2,y-2,x+2,y+2],90,270,fill=WT[3])
        if L>tail:
            hx,hy=pos(L)
            m,md=mask(); circ(md,(hx,hy),7); md.polygon([(hx,hy-6),(hx-13,hy-3),(hx-12,hy),(hx-3,hy),(hx-11,hy+6),(hx,hy+7)],fill=255); paint(s,m,WT); d=ImageDraw.Draw(s)
            for sg in (0,1):
                d.line([(hx+1+sg*3,hy-6),(hx+5+sg*4,hy-12),(hx+10+sg*4,hy-13)],fill=GO[2],width=2)
            d.rectangle([hx-4,hy-4,hx-2,hy-2],fill=(24,12,36,255)); d.point((hx-4,hy-4),fill=WT[3])
            d.line([(hx-9,hy+1),(hx-14,hy+6),(hx-11,hy+10)],fill=GO[3])
    if 18<=t<=23:
        u=(t-18)/6
        for i in range(3):
            if u>i*.18: ring(s,tg[0],tg[1]+6,(u-i*.18)*34+7,WT[3] if i==0 else WT[2],int(255*(1-u*.8)))
        if u<.75:
            k=math.sin(min(1,u*1.2+.2)*math.pi); m,md=mask()
            for dx,f in ((-14,.5),(-7,.75),(0,1.1),(7,.7),(14,.45)):
                h=28*f*k; x=tg[0]+dx
                md.polygon([(x-3.5,tg[1]+8),(x-1,tg[1]+8-h),(x+1,tg[1]+8-h),(x+3.5,tg[1]+8)],fill=255); circ(md,(x,tg[1]+6-h),2.2*k+.5)
            md.ellipse([tg[0]-18,tg[1]+4,tg[0]+18,tg[1]+11],fill=255); paint(s,m,WT); d=ImageDraw.Draw(s)
        sparks(d,tg[0],tg[1],u,12,18,WT,14)
# ---- GA: mat troi Dong Ho + nui vang troi
def back_ga(s,t,c):
    g=grow(t,6,12,20,23)
    if not g: return
    l=layer(); d=ImageDraw.Draw(l); x,y=c[0],c[1]+8-int(14*g); R=23*g+3; a=int(255*g)
    for i in range(16):
        an=i*math.pi/8+t*.1; r1=R+3; r2=R+(15 if i%2 else 10)
        d.polygon([(x+r1*math.cos(an-.13),y+r1*math.sin(an-.13)),(x+r2*math.cos(an),y+r2*math.sin(an)),(x+r1*math.cos(an+.13),y+r1*math.sin(an+.13))],fill=(255,140,28,a))
    d.ellipse([x-R,y-R,x+R,y+R],fill=(216,56,28,a),outline=(36,16,28,a)); d.ellipse([x-R*.72,y-R*.72,x+R*.72,y+R*.72],outline=(255,204,52,a),width=2)
    put(s,l)
def mountain(s,x,gy,h,w):
    if h<3: return
    d=ImageDraw.Draw(s)
    d.polygon([(x-w,gy),(x-w*.45,gy-h*.62),(x-w*.2,gy-h*.5),(x,gy-h),(x+w*.35,gy-h*.55),(x+w*.55,gy-h*.68),(x+w,gy)],fill=EA[2],outline=(36,16,28,255))
    d.polygon([(x,gy-h+1),(x+w*.35,gy-h*.55),(x+w*.55,gy-h*.66),(x+w-2,gy-1),(x+1,gy-1)],fill=EA[1])
    d.polygon([(x-w*.22,gy-h*.56),(x,gy-h),(x+w*.24,gy-h*.64),(x+w*.06,gy-h*.72),(x-w*.04,gy-h*.6)],fill=GO[3])
    d.line([(x-w*.6,gy-h*.34),(x-w*.4,gy-h*.56)],fill=EA[3])
def front_ga(s,t,m0,tg):
    d=ImageDraw.Draw(s); roar(d,(m0[0]-1,m0[1]),t,GO[3])
    gy=tg[1]+9
    up={14:.3,15:.75,16:1.1,17:1,18:1,19:1,20:.8,21:.5,22:.25}.get(t,0)
    if 12<=t<=15:
        u=(t-11)/4
        for j in range(3):
            v=max(0,u-j*.18); x=m0[0]+(tg[0]-m0[0])*v; d.ellipse([x-4,gy-3,x+4,gy+2],fill=EA[2]); d.ellipse([x-3,gy-5,x+1,gy-1],fill=EA[3])
    if up:
        mountain(s,tg[0]-15,gy,17*up,10); mountain(s,tg[0]+20,gy+1,19*up,11); mountain(s,tg[0]+1,gy+2,34*up,16)
    if 15<=t<=23:
        u=(t-15)/9
        for i in range(2): ring(s,tg[0]+2,gy,16+u*26-i*6,EA[3],int(255*(1-u)))
        sparks(ImageDraw.Draw(s),tg[0],gy-6,u,14,24,[EA[1],EA[2],EA[3],EA[4]],20)
# ---- NGUA: vet lua dai + vong lua lon
def back_ngua(s,t,c):
    g=grow(t,6,11,18,22)
    if not g: return
    heat(s,lambda md,sc: flames(md,c[0]+2,c[1]+29,34*g*sc,29*sc*g+1,t*1.5),0)
def front_ngua(s,t,m0,tg):
    d=ImageDraw.Draw(s); roar(d,(m0[0]-1,m0[1]),t,FR[3]); gy=tg[1]+7
    if 10<=t<=12: m,md=mask(); circ(md,m0,(t-8)*1.4); paint(s,m,FR)
    if 13<=t<=17:
        u=(t-12)/5; end=lerp(m0,tg,u)
        def beam(md,sc):
            for j in range(30):
                v=j/29*u; p=lerp(m0,tg,v); circ(md,(p[0],p[1]+math.sin(j*.7-t*2)*1.2),max(1,(2+4*v/max(u,.01))*sc))
        heat(s,beam,0)
        x=m0[0]-6
        while x>end[0]:
            heat(s,lambda md,sc,x=x: flames(md,x,gy+3,(7+(int(x)%5))*sc,3*sc,t*1.4+x),0); x-=10
    if 17<=t<=23:
        u=(t-17)/7; k=math.sin(min(1,u*.9+.2)*math.pi)
        R=12+u*10
        pts=sorted([(tg[0]+R*1.35*math.cos(i*math.pi/5+.3),gy+R*.45*math.sin(i*math.pi/5+.3)) for i in range(10)],key=lambda p:p[1])
        for i,(x,y) in enumerate(pts):
            if y<=gy: heat(s,lambda md,sc,x=x,y=y,i=i: flames(md,x,y,(11*k+2)*sc,4.5*sc,t*1.6+i),0)
        heat(s,lambda md,sc: flames(md,tg[0],gy,26*k*sc,10*sc,t*1.4),0)
        for i,(x,y) in enumerate(pts):
            if y>gy: heat(s,lambda md,sc,x=x,y=y,i=i: flames(md,x,y,(11*k+2)*sc,4.5*sc,t*1.6+i),0)
        ring(s,tg[0],gy,R*1.35+6,FR[2],int(240*(1-u))); sparks(ImageDraw.Draw(s),tg[0],tg[1],u,14,20,FR,-8)
# ten: sprite, mieng, sau lung, truoc mat, danh lan
P=[('voi','Voi · Trống đồng giáng sáng','L5',(32,21),back_voi,front_voi,False),
   ('cu','Cú · Trăng rằm nuốt bóng','D5',(32,34),back_cu,front_cu,False),
   ('nghe','Nghê · Gầm, dây lá vàng siết','N5',None,back_nghe,front_nghe,False),
   ('ca','Cá chép · Long Thần phun rồng','W5',None,back_ca,front_ca,True),
   ('ga','Gà · Gáy, núi vàng trồi','E5',None,back_ga,front_ga,True),
   ('ngua','Ngựa · Vệt lửa, vòng lửa lớn','F5',None,back_ngua,front_ngua,True)]
MOUTHS={'N5':(30,36),'W5':(13,29),'E5':(8,24),'F5':(9,26)}
def frame(cfg,t):
    name,title,sp,mouth,back,front,area=cfg
    mouth=mouth or MOUTHS[sp]
    im=load(S+{'L5':'quang-voi-5','D5':'am-cu-5','N5':'moc-nghe-5','W5':'thuy-ca-chep-5','E5':'tho-ga-5','F5':'hoa-ngua-5'}[sp]+'.png'); s=Image.new('RGBA',(W_,H_),(63,107,52,255)); ox,oy=70,8
    br=[0,0,-1,-1,-1,-1,0,0][t%8]
    dy={10:1,11:1,12:2,13:-1,14:-1,15:-1}.get(t,br); dx={12:1,13:2,14:2,15:1}.get(t,0)
    w=[0,1,1,1,0,-1,-1,-1][t%8]
    if 10<=t<=12: w=2
    if 13<=t<=15: w=-2
    ov=pose(im,49,dy,w,14,0)
    back(s,t,(ox+32,oy+28))
    s.alpha_composite(ov.crop((0,65,72,88)),(ox-4,oy+49))
    full=Image.new('RGBA',(W_,H_+32)); full.alpha_composite(ov.crop((0,0,72,65)),(ox-4+dx,oy)); s.alpha_composite(full.crop((0,16,W_,16+H_)))
    tg=(22,50); d=ImageDraw.Draw(s)
    hit={'voi':(16,17,18,19),'cu':(18,19),'nghe':(19,20),'ca':(19,20),'ga':(16,17),'ngua':(18,19)}[name]
    m0=(ox+mouth[0]+dx,oy+mouth[1]+dy)
    others=[(8,64),(46,62)] if area else []
    for x,y in others: creep(d,x,y,t in hit)
    lift=int({16:1,17:.9,18:.9,19:.9,20:.7,21:.45,22:.2}.get(t,0)*24) if name=='ga' else 0
    creep(d,tg[0],tg[1]-lift,t in hit)
    if name=='ca': front(s,t,m0,tg,(ox+11,oy+43))
    else: front(s,t,m0,tg)
    return s
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
for fn,grp in (('pure 1',P[:3]),('pure 2',P[3:])):
    frames=[]
    for t in range(24):
        B=Image.new('RGB',(700,3*416+4),(34,27,20)); d=ImageDraw.Draw(B)
        for k,cfg in enumerate(grp):
            y=k*416; d.text((12,y+18),cfg[1],font=F,fill=(255,211,90),anchor='lm')
            B.paste(frame(cfg,t).resize((700,380),0).convert('RGB'),(0,y+36))
        frames.append(B)
    frames[0].save(fn+'.gif',save_all=True,append_images=frames[1:],duration=80,loop=0)
    W=Image.new('RGB',(5*420,3*228),(0,0,0))
    for i,t in enumerate((3,12,15,18,21)):
        for k in range(3): W.paste(frames[t].crop((0,k*416+36,700,k*416+416)).resize((420,228),0),(i*420,k*228))
    W.save(fn+'.png')
