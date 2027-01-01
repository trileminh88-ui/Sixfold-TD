import math, random
from PIL import Image,ImageDraw,ImageFont
W_,H_=140,76
def load(p):
    im=Image.open(p).convert('RGBA'); c=Image.new('RGBA',(64,64)); c.alpha_composite(im,((64-im.width)//2,64-im.height-(1 if im.height<64 else 0))); return c
def pose(im,cut,dy,w,x0,side):
    out=Image.new('RGBA',(72,88))
    out.alpha_composite(im.crop((0,cut,64,64)),(4,cut+16))
    for x in range(64):
        d=x-32; k=max(0,abs(d)-x0)/max(1,32-x0) if (side==0 or d*side>0) else 0
        s=dy+round(w*k)
        if s<0:
            fill=im.crop((x,cut-1,x+1,cut))
            for g in range(cut+s,cut): out.alpha_composite(im.crop((x,g,x+1,g+1)),(x+4,g+16))
        out.alpha_composite(im.crop((x,0,x+1,cut)),(x+4,16+s))
    return out
def mask(): m=Image.new('L',(W_,H_),0); return m,ImageDraw.Draw(m)
def paint(s,m,pal):   # pal: vien, giua, sang, loi
    p=m.load(); q=s.load()
    on=lambda a,b: 0<=a<W_ and 0<=b<H_ and p[a,b]
    for y in range(H_):
        for x in range(W_):
            if not p[x,y]: continue
            n=on(x-1,y) and on(x+1,y) and on(x,y+1) and on(x,y-1)
            n2=n and on(x-2,y) and on(x+2,y) and on(x,y+2) and on(x,y-2)
            q[x,y]=pal[0] if not n else pal[3] if n2 else pal[2] if not on(x,y-2) else pal[1]
def C(h,a=255): return tuple(int(h[i:i+2],16) for i in (1,3,5))+(a,)
LT=[C('#c8820c'),C('#ffcc34'),C('#fff08c'),C('#ffffff')]
DK=[C('#1c0c38'),C('#58309c'),C('#8454d0'),C('#e0c8ff')]
FR=[C('#9a1a10'),C('#f05a18'),C('#ffa024'),C('#ffec80')]
LF=[C('#14401c'),C('#2f8a34'),C('#5cbc3c'),C('#c8f070')]
RK=[C('#3a2410'),C('#8a6230'),C('#b8904c'),C('#e4c888')]
def lerp(a,b,u): return (a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u)
def arc(a,b,u,h): x,y=lerp(a,b,u); return (x,y-h*math.sin(u*math.pi))
def circ(d,p,r): d.ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],fill=255)
def star(d,p,r,c,core=(255,255,255,255)):
    x,y=int(p[0]),int(p[1])
    d.line([(x-r,y),(x+r,y)],fill=c); d.line([(x,y-r),(x,y+r)],fill=c)
    h=max(1,r//2); d.line([(x-h,y-h),(x+h,y+h)],fill=c); d.line([(x-h,y+h),(x+h,y-h)],fill=c)
    d.rectangle([x-1,y-1,x+1,y+1],fill=core)
def ring(s,x,y,r,c,a):
    lay=Image.new('RGBA',(W_,H_)); ImageDraw.Draw(lay).ellipse([x-r,y-r*.4,x+r,y+r*.4],outline=c[:3]+(max(0,a),)); s.alpha_composite(lay)
def sparks(d,x,y,u,n,R,cols,g=8):
    for i in range(n):
        an=math.pi*(1+(i+.5)/n); r=R*(.35+u)*(1 if i%2 else .75)
        px,py=int(x+r*math.cos(an)),int(y+r*math.sin(an)+g*u*u)
        d.rectangle([px,py,px+(1 if u<.5 else 0),py+(1 if u<.5 else 0)],fill=cols[2 if i%2 else 3])
# ---- hieu ung tung he ; t: 10-12 tu luc, 13-18 bay, 19-23 no
def fx_light(s,k,t,m0,tg):
    d=ImageDraw.Draw(s)
    if 10<=t<=12:
        r=(t-9)+k; star(d,m0,r+2,LT[1]); m,md=mask(); circ(md,m0,r*.8); paint(s,m,LT)
    if k==0 and 13<=t<=18:
        u=(t-12)/7
        for j in range(4):
            v=u-j*.09
            if v>0: star(d,lerp(m0,tg,v),5-j,LT[1] if j<2 else LT[0],LT[3] if j<2 else LT[2])
    if k>0 and 13<=t<=19:
        w={13:1,14:3,15:3,16:3,17:2,18:1,19:1}[t]+(k==2)
        end=lerp(m0,tg,min(1,(t-12)/2))
        for col,ex in ((LT[0],2),(LT[2],0),(LT[3],-2)):
            if w+ex>0: d.line([m0,end],fill=col,width=w+ex)
        if k==2:
            for sg in (-1,1):
                pts=[arc(m0,tg,i/20,sg*13) for i in range(int(20*min(1,(t-12)/4))+1)]
                if len(pts)>1: d.line(pts,fill=LT[1],width=1); star(d,pts[-1],3,LT[2])
        for j in range(5):
            v=(j*.21+t*.13)%1; p=lerp(m0,end,v); d.point((p[0],p[1]-4+(j%2)*8),fill=LT[2])
    if (15 if k else 19)<=t<=23:
        t0=15 if k else 19; u=(t-t0)/(24-t0)
        if u<.75: star(d,tg,int((7+5*k)*math.sin(min(1,u*1.5+.25)*math.pi))+2,LT[1])
        sparks(d,tg[0],tg[1],u,9+3*k,8+4*k,LT,6)
        if k==2: ring(s,tg[0],tg[1]+5,8+u*22,LT[2],int(255*(1-u)))
def crescent(s,p,r,ang):
    m,md=mask(); circ(md,p,r)
    md.ellipse([p[0]+math.cos(ang)*r*.65-r*.9,p[1]+math.sin(ang)*r*.65-r*.9,p[0]+math.cos(ang)*r*.65+r*.9,p[1]+math.sin(ang)*r*.65+r*.9],fill=0); paint(s,m,DK)
def fx_dark(s,k,t,m0,tg):
    d=ImageDraw.Draw(s)
    if 10<=t<=12:
        r=t-8+k
        for i in range(6):
            an=i*math.pi/3+t*.9; R=(13-t)*3+4; d.line([(m0[0]+R*math.cos(an),m0[1]+R*math.sin(an)),(m0[0]+(R-3)*math.cos(an+.3),m0[1]+(R-3)*math.sin(an+.3))],fill=DK[2])
        m,md=mask(); circ(md,m0,r*.8); paint(s,m,DK)
    if 13<=t<=18:
        u=(t-12)/7
        if k==0:
            m,md=mask()
            for j in range(12):
                v=u-j*.022
                if v>0: p=arc(m0,tg,v,6); circ(md,(p[0],p[1]+math.sin(j*1.3+t)*j*.25),4*(1-j/13))
            paint(s,m,DK)
        else:
            for sg,h in (((1,14),) if k==1 else ((1,16),(-1,16))):
                for lag,r in ((.22,3),(.11,4),(0,7 if k==1 else 7)):
                    v=u-lag
                    if v>0: crescent(s,arc(m0,tg,v,sg*h),r,t*1.9*sg+lag*8)
    if 19<=t<=23:
        u=(t-19)/5; R=7+4*k
        for i in range(2+k):
            rr=R*(1-u*.5)+i*3; a0=t*55+i*120
            d.arc([tg[0]-rr,tg[1]-rr*.7,tg[0]+rr,tg[1]+rr*.7],a0,a0+150,fill=DK[2 if i%2 else 1],width=2 if u<.5 else 1)
        if u<.45: m,md=mask(); circ(md,tg,3+k*2); paint(s,m,DK)
        sparks(d,tg[0],tg[1],u,8+3*k,9+4*k,DK,2)
        if k==2: ring(s,tg[0],tg[1]+5,10+u*20,DK[3],int(230*(1-u)))
def flames(md,x,y,h,wd,ph):
    for i,(dx,f) in enumerate(((-1,.6),(-.5,.9),(0,1.15),(.5,.8),(1,.55))):
        H=h*f*(1+.18*math.sin(ph*2+i*2)); bx=x+dx*wd
        md.polygon([(bx-3,y+2),(bx-1.5,y-H*.45),(bx+math.sin(ph+i)*2,y-H),(bx+1.5,y-H*.4),(bx+3,y+2)],fill=255)
    md.ellipse([x-wd-2,y-2*wd/8,x+wd+2,y+4],fill=255)
def heat(s,draw,c):
    for sc,col in ((1,FR[0]),(.8,FR[1]),(.55,FR[2]),(.28,FR[3])):
        m,md=mask(); draw(md,sc); p=m.load(); q=s.load()
        for y in range(H_):
            for x in range(W_):
                if p[x,y]: q[x,y]=col
def fx_fire(s,k,t,m0,tg):
    d=ImageDraw.Draw(s)
    if 10<=t<=12:
        m,md=mask(); r=(t-9)+k; circ(md,m0,r); md.polygon([(m0[0]-r,m0[1]),(m0[0],m0[1]-r*2.4),(m0[0]+r,m0[1])],fill=255); paint(s,m,FR)
    if 13<=t<=18:
        u=(t-12)/6.5; R=(4,5.5,7)[k]; hh=(7,11,5)[k]
        p=arc(m0,tg,u,hh)
        def ball(md,sc):
            for j in range(22):
                v=u-j*.017*(.4+sc*.6)
                if v<0: break
                q=arc(m0,tg,v,hh); circ(md,(q[0],q[1]+math.sin(j*.9-t*2)*j*.2),R*sc*(1-j/24)**.9)
            for sg in (-1,1):
                md.polygon([(p[0],p[1]+sg*R*sc),(p[0]+R*sc*(2.2+(t+sg)%2*.6),p[1]+sg*R*sc*1.5),(p[0]+R*sc*.8,p[1])],fill=255)
        heat(s,ball,0)
        if k==2:
            for sg in (-1,1):
                v=u-.12
                if v>0: q=arc(m0,tg,v,hh+sg*11); m,md=mask(); circ(md,q,2.6); md.polygon([(q[0],q[1]-2),(q[0]+8,q[1]-sg),(q[0],q[1]+2)],fill=255); paint(s,m,FR)
    if 19<=t<=23:
        u=(t-19)/5; H=(13,19,28)[k]*math.sin(min(1,u*.9+.18)*math.pi)
        heat(s,lambda md,sc: flames(md,tg[0],tg[1]+5,H*sc,(6,9,13)[k]*sc,t*1.4),0)
        sparks(d,tg[0],tg[1],u,8+3*k,10+5*k,FR,-6)
        ring(s,tg[0],tg[1]+6,9+u*(10+6*k),FR[2],int(230*(1-u)))
def leaf(s,p,ang,r):
    m,md=mask(); c,si=math.cos(ang),math.sin(ang)
    md.polygon([(p[0]+c*r,p[1]+si*r),(p[0]-si*r*.6,p[1]+c*r*.6),(p[0]-c*r,p[1]-si*r),(p[0]+si*r*.6,p[1]-c*r*.6)],fill=255); paint(s,m,LF)
    ImageDraw.Draw(s).line([(p[0]-c*r*.6,p[1]-si*r*.6),(p[0]+c*r*.6,p[1]+si*r*.6)],fill=LF[3])
def whip(s,a,tip,ctl,leaves=True):
    d=ImageDraw.Draw(s)
    pts=[]
    for i in range(41):
        u=i/40; v=1-u
        pts.append((v*v*a[0]+2*u*v*ctl[0]+u*u*tip[0], v*v*a[1]+2*u*v*ctl[1]+u*u*tip[1]))
    d.line(pts,fill=LF[0],width=2); 
    for i in range(0,40,2): d.point(pts[i],fill=LF[2])
    if leaves:
        for n,i in enumerate((9,17,25,33)): p=pts[i]; leaf(s,(p[0],p[1]+(-2 if n%2 else 2)),(-1)**n*.9+.2,2.6)
    leaf(s,pts[-1],math.atan2(pts[-1][1]-pts[-4][1],pts[-1][0]-pts[-4][0]),4.5)
def fx_wood(s,k,t,m0,tg):
    d=ImageDraw.Draw(s)
    if 10<=t<=12:
        for i in range(3+k):
            an=i*2*math.pi/(3+k)+t*.8; R=11-(t-10)*2+k*2; leaf(s,(m0[0]+R*math.cos(an),m0[1]+R*.7*math.sin(an)),an+1.6,2.6)
    if k==0 and 13<=t<=18:
        u=(t-12)/7
        for lag,r in ((.2,2.5),(0,5)):
            v=u-lag
            if v>0:
                p=arc(m0,tg,v,9); leaf(s,p,t*1.7+lag*9,r)
                for j in (1,2,3):
                    if v-j*.04>0: d.point(arc(m0,tg,v-j*.04,9),fill=LF[3])
    if k>0 and 13<=t<=20:
        mid=lerp(m0,tg,.5)
        for sg in ((1,) if k==1 else (1,-1)):
            if   t==13: tip,c=(m0[0]+4,m0[1]-18),(m0[0]+14,m0[1]-12)
            elif t==14: tip,c=(m0[0]-8,m0[1]-22),(m0[0]+6,m0[1]-20)
            elif t==15: tip,c=(mid[0]-4,mid[1]-18),(m0[0]-8,m0[1]-26)
            elif t==16: tip,c=tg,(mid[0],mid[1]-20)
            elif t in (17,18): tip,c=tg,(mid[0],mid[1]+7+(t-17)*3)
            else: u=(t-18)/3; tip,c=lerp(tg,m0,u),(mid[0]+u*8,mid[1]+12)
            if sg<0: tip=(tip[0],min(H_-4,2*tg[1]-tip[1]) if t<16 else tip[1]); c=(c[0],min(H_-3,2*mid[1]-c[1]) if t<=16 else mid[1]-8-(t-17)*3)
            whip(s,m0,tip,c,t!=15)
    if (16 if k else 19)<=t<=23:
        t0=16 if k else 19; u=(t-t0)/(24-t0)
        if u<.3: star(d,tg,6+3*k,LF[3])
        for i in range(5+3*k):
            an=math.pi*(1+(i+.5)/(5+3*k)); R=(8+4*k)*(.4+u)
            leaf(s,(tg[0]+R*math.cos(an),tg[1]+R*math.sin(an)+u*u*14),an+t,2.8 if u<.6 else 2)
        if k==2: ring(s,tg[0],tg[1]+6,10+u*18,LF[3],int(220*(1-u)))
def rock(s,p,r,ph):
    m,md=mask(); md.polygon([(p[0]+r*math.cos(ph+i*math.pi/3)*(1 if i%2 else .75),p[1]+r*math.sin(ph+i*math.pi/3)*(1 if i%2 else .75)) for i in range(6)],fill=255); paint(s,m,RK)
def dust(s,x,y,u,R):
    lay=Image.new('RGBA',(W_,H_)); ld=ImageDraw.Draw(lay)
    for i,dx in enumerate((-1,-.55,.55,1,0)):
        cx=x+dx*R*(.5+u); r=R*.34*(1-u*.4)+(i%2)
        ld.ellipse([cx-r,y-r*.7-u*3,cx+r,y+r*.7-u*3],fill=(196,164,112,int(220*(1-u))))
    s.alpha_composite(lay)
def spikes(s,x,y,h,wd):
    d=ImageDraw.Draw(s)
    for dx,f in ((-1,.55),(1,.65),(-.45,.85),(.5,.75),(0,1.1)):
        H=h*f; bx=x+dx*wd
        if H<2: continue
        d.polygon([(bx-4,y),(bx,y-H),(bx+4,y)],fill=RK[1],outline=RK[0]); d.polygon([(bx-3,y-1),(bx,y-H+2),(bx,y-1)],fill=RK[3]); d.line([(bx-4,y),(bx+4,y)],fill=RK[0])
# hieu ung dat da duyet (v9): mo dat boc trung, nui phu co troi len hat quai
EA=[C('#3a1c0a'),C('#7a4a20'),C('#b8823c'),C('#e8c070'),C('#fff0c0')]
GR=[C('#136030'),C('#26963a'),C('#6ccc3c'),C('#c8f468')]
def noise(a,b=0):
    def h(i,j): return (math.sin(i*127.1+j*311.7)*43758.5453)%1
    i,j=math.floor(a),math.floor(b); u,v=a-i,b-j; u=u*u*(3-2*u); v=v*v*(3-2*v)
    return (h(i,j)*(1-u)+h(i+1,j)*u)*(1-v)+(h(i,j+1)*(1-u)+h(i+1,j+1)*u)*v
def upness(t): return (0,.4,.85,1,1,1,.75,.45,.18)[t-15] if 15<=t<=23 else 0
def fx_earth(s,k,t,m0,tg):
    d=ImageDraw.Draw(s); gy=int(tg[1])+7; HX=int(tg[0])
    H=(16,25,36)[k]; Wd=(11,15,19)[k]
    if 13<=t<=17:
        for j in range(3):
            u=max(0,min(1,(t-12)/4*1.4-j*.2))
            if 0<u<1:
                x=m0[0]+4+(HX+Wd-m0[0]-4)*u; r=(3+k)*(1-u*.4)
                d.ellipse([x-r,gy-1-r,x+r,gy-1+r*.5],fill=EA[2]); d.ellipse([x-r*.6-1,gy-1-r*.8-1,x,gy-2],fill=EA[3])
    up=upness(t)
    if up>0:
        hh=H*up; px=s.load()
        for i in range(-Wd,Wd+1):
            u=(i+Wd)/(2*Wd); prof=max(1-abs(u-.5)/.3,(1-abs(u-.2)/.2)*.62,(1-abs(u-.8)/.2)*.7,0)
            h=round(hh*prof+(noise(i*.5,3)-.5)*3); x=HX+i
            if not 0<=x<W_ or h<=0: continue
            cap=h-4-noise(i*.8,9)*3
            for j in range(h):
                y=gy+2-j
                if j>cap: c=GR[2] if i<0 else GR[1]
                elif i<-Wd*.4: c=EA[2]
                elif i<4: c=EA[1] if noise(i*.3,j*.3)>.55 else EA[2]
                else: c=EA[0] if noise(i*.3,j*.3)>.5 else EA[1]
                if 0<=y<H_: px[x,y]=c
            if 0<=gy+2-h<H_: px[x,gy+2-h]=(26,14,24,255)
            if h>3 and 0<=gy+3-h<H_: px[x,gy+3-h]=GR[3]
    if 16<=t<=23:
        u=(t-16)/8
        ring(s,HX,gy,Wd+4+u*12,EA[3],int(255*(1-u*.7))); 
        for sg,seed in ((-1,52),(1,53)):
            rnd=random.Random(seed)
            for n in range(5+k*2):
                an=rnd.random()*6.283; sp=(.4+rnd.random()*.6)*(12+k*5)
                x=HX+sg*Wd*.6+math.cos(an)*sp*u; y=gy-6+math.sin(an)*sp*u*.6-14*u*rnd.random()+22*u*u
                if u<.85: d.rectangle([x,y,x+(1 if u<.5 else 0),y+(1 if u<.5 else 0)],fill=EA[4-n%2-(u>.6)])
def creep(d,x,y,hit):
    c='#ffffff' if hit else '#c83218'; e='#ffffff' if hit else '#6e140f'
    d.ellipse([x-9,y+3,x+9,y+8],fill='#2a4a26'); d.ellipse([x-8,y-7,x+8,y+6],fill=e,outline='#24101c'); d.ellipse([x-7,y-7,x+5,y+3],fill=c)
    for dx in (-4,2): d.rectangle([x+dx,y-3,x+dx+2,y],fill='#180c24')
def frame(cfg,k,t):
    path,mouth,cut,x0,side,amp=cfg['forms'][k]; im=load(path)
    s=Image.new('RGBA',(W_,H_),(63,107,52,255)); ox,oy=70,8
    breathe=[0,0,-1,-1,-1,-1,0,0][t%8]; w=amp*[0,1,2,1,0,-1,-2,-1][t%8]
    dy={10:1,11:2,12:2,13:-3,14:-2,15:-1}.get(t,breathe); dx={12:1,13:2,14:2,15:1}.get(t,0)
    if 10<=t<=12: w=amp*2
    if 13<=t<=15: w=-amp*2
    if cfg['fx'] is fx_earth: dy={10:-1,11:-2,12:-2,13:2,14:3,15:2}.get(t,breathe); dx={13:-2,14:-2,15:-1}.get(t,0)
    if (cfg['fx'] is fx_light and k>0) or (cfg['fx'] is fx_fire and k==2): dy=max(dy,-1)
    ov=pose(im,cut,dy,w,x0,side)
    # chan be dung yen, than giat lui
    top=ov.crop((0,0,72,cut+16)); bot=ov.crop((0,cut+16,72,88))
    s.alpha_composite(bot,(ox-4,oy+cut)); full=Image.new('RGBA',(W_,H_+32)); full.alpha_composite(top,(ox-4+dx,oy)); s.alpha_composite(full.crop((0,16,W_,16+H_)))
    tg=(18,52); d=ImageDraw.Draw(s); hit=t in ((16,17) if k and cfg['fx'] in (fx_light,fx_wood) else (19,20))
    if k==2 and cfg['fx'] is fx_earth: hit=t in (17,18)
    if cfg['fx'] is fx_earth:
        cfg['fx'](s,k,t,(ox+mouth[0]+dx,oy+mouth[1]+dy),tg); d=ImageDraw.Draw(s)
        creep(d,tg[0],tg[1]-int((10,17,24)[k]*upness(t)),t in (16,17))
    else:
        creep(d,tg[0],tg[1],hit)
        cfg['fx'](s,k,t,(ox+mouth[0]+dx,oy+mouth[1]+dy),tg)
    return s
T='../v14/tw/'
LINES={
 'voi':dict(fx=fx_light,title=['Dạng 1 · Đốm sáng','Dạng 2 · Tia sáng','Dạng 3 · Ba tia hội tụ'],forms=[('../../sprites/single/quang-voi-1.png',(32,41),50,12,0,1),('../../sprites/single/quang-voi-2.png',(31,20),49,14,0,1),('../../sprites/single/quang-voi-3.png',(11,25),49,14,0,1)]),
 'cu':dict(fx=fx_dark,title=['Dạng 1 · Đốm bóng tối','Dạng 2 · Lưỡi liềm','Dạng 3 · Song nguyệt'],forms=[('o1.png',(32,39),50,9,0,1),(T+'T1.png',(32,30),48,11,1,1),('o3.png',(32,39),51,13,0,3)]),
 'ngua':dict(fx=fx_fire,title=['Dạng 1 · Khạc lửa','Dạng 2 · Cầu lửa','Dạng 3 · Mưa lửa'],forms=[('../../sprites/single/hoa-ngua-1.png',(15,27),50,9,1,2),('../../sprites/single/hoa-ngua-2.png',(13,27),48,11,1,2),('../../sprites/single/hoa-ngua-3.png',(9,24),46,11,1,3)]),
 'nghe':dict(fx=fx_wood,title=['Dạng 1 · Phóng lá','Dạng 2 · Quất roi lá','Dạng 3 · Song tiên'],forms=[('n1.png',(30,40),50,9,1,2),('n2.png',(27,39),48,12,1,2),('n3.png',(28,40),48,14,1,2)]),
 'ga':dict(fx=fx_earth,title=['Dạng 1 · Mô đất','Dạng 2 · Đồi đất','Dạng 3 · Núi trồi'],forms=[('g1.png',(30,42),48,10,0,1),(T+'T5.png',(10,26),46,12,1,2),('g3.png',(6,22),45,10,1,3)]),
}
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
import sys
for name,cfg in [(n,LINES[n]) for n in (sys.argv[1:] or LINES)]:
    frames=[]
    for t in range(24):
        S=Image.new('RGB',(700,3*416+4),(34,27,20)); d=ImageDraw.Draw(S)
        for k in range(3):
            y=k*416; d.text((12,y+18),cfg['title'][k],font=f,fill=(255,211,90),anchor='lm')
            S.paste(frame(cfg,k,t).resize((700,380),0).convert('RGB'),(0,y+36))
        frames.append(S)
    frames[0].save(f'dong {name}.gif',save_all=True,append_images=frames[1:],duration=80,loop=0)
    Wd=Image.new('RGB',(2800,1252))
    for i,t in enumerate((14,16,18,22)): Wd.paste(frames[t],(i*700,0))
    Wd.resize((1400,626)).save(f'ck_{name}.png')
