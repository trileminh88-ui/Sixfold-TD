import math
exec(open('../v17/five.py').read().split("T='../v14/tw/'")[0].split("def frame(cfg,k,t):")[0])
PU_=[C('#1c0c38'),C('#6a3cc0'),C('#b48cf4'),C('#f4e8ff')]
IC=[C('#153a78'),C('#2c7cd0'),C('#78c8ff'),C('#eefaff')]
BT_=[C('#1c1240'),C('#e0a800'),C('#ffe81f'),C('#fffde0')]
ST_=[C('#3a2008'),C('#b06a18'),C('#f0b030'),C('#fff4b0')]
PKc=[C('#8a2450'),C('#e0588c'),C('#ff9cc0'),C('#ffe4ee')]
def pose(im,cut,dy,w,x0,side):   # lap ho bang chinh diem anh goc, khong keo vien
    out=Image.new('RGBA',(72,88)); out.alpha_composite(im.crop((0,cut,64,64)),(4,cut+16))
    for x in range(64):
        d=x-32; k=max(0,abs(d)-x0)/max(1,32-x0) if (side==0 or d*side>0) else 0
        sh=dy+round(w*k)
        if sh<0: out.alpha_composite(im.crop((x,cut+sh,x+1,cut)),(x+4,cut+sh+16))
        out.alpha_composite(im.crop((x,0,x+1,cut)),(x+4,16+sh))
    return out
def body(path,k,t,cut,x0,side,amp,flap=1):
    im=load(path); ox,oy=70,8
    br=[0,0,-1,-1,-1,-1,0,0][t%8]; w=amp*[0,1,2,1,0,-1,-2,-1][t%8]
    dy={10:1,11:2,12:2,13:-3,14:-2,15:-1}.get(t,br); dx={12:1,13:2,14:2,15:1}.get(t,0)
    if 10<=t<=12: w=amp*2*flap
    if 13<=t<=15: w=-amp*2*flap
    ov=pose(im,cut,dy,round(w),x0,side)
    return ov,ox,oy,cut,dx,dy
def put(s,b):
    ov,ox,oy,cut,dx,dy=b
    s.alpha_composite(ov.crop((0,cut+16,72,88)),(ox-4,oy+cut))
    full=Image.new('RGBA',(W_,H_+32)); full.alpha_composite(ov.crop((0,0,72,cut+16)),(ox-4+dx,oy)); s.alpha_composite(full.crop((0,16,W_,16+H_)))
def heart(s,x,y,r):
    m,md=mask(); circ(md,(x-r*.55,y),r*.65); circ(md,(x+r*.55,y),r*.65); md.polygon([(x-r*1.15,y+r*.15),(x+r*1.15,y+r*.15),(x,y+r*1.4)],fill=255); paint(s,m,PKc)

GD=[C('#6a3a06'),C('#d8960c'),C('#ffd02c'),C('#fff6b0')]
def blob(s,p,r,pal):
    m,md=mask(); circ(md,p,r); paint(s,m,pal)
def flame(s,x,y,r,pal=FR):
    if r<.8: return
    m,md=mask(); circ(md,(x,y),r); md.polygon([(x-r,y),(x,y-r*2.7),(x+r,y)],fill=255); paint(s,m,pal)
# ---- Trau Vang: song dat vang, mo trau go sang tru ban
def ally_bo(s,k,t):
    s.alpha_composite(load('ally.png').crop((4,0,60,64)),(0,-5))
def sword(s,x,y,h):
    d=ImageDraw.Draw(s)
    d.polygon([(x,y-h),(x+3,y-h+4),(x+3,y+3),(x-3,y+3),(x-3,y-h+4)],fill=GD[2],outline=GD[0]); d.line([(x,y-h+3),(x,y+1)],fill=GD[3])
    d.rectangle([x-6,y+3,x+6,y+5],fill=GD[1],outline=GD[0]); d.rectangle([x-1,y+6,x+1,y+10],fill=(150,84,30,255),outline=GD[0])
def fx_bull(s,k,t,m0):
    E=[(52,67),(32,68),(12,67)]; d=ImageDraw.Draw(s)
    for i,e in enumerate(E): creep(d,e[0],e[1],t in (14+i*2,15+i*2))
    if 9<=t<=12:
        for i in range(3): dust(s,92+i*10+(t-9)*3,64,(t-9)/4,3+k)
    for i in range(7):
        x=72-i*11; t0=13+i; 
        if t0<=t<=t0+4:
            h=(7,13+k*3,11+k*2,7,3)[t-t0]*(1 if i%2==0 else .75); w=4+k
            d=ImageDraw.Draw(s)
            d.polygon([(x-w,70),(x-1,70-h),(x+w,70)],fill=GD[1],outline=GD[0]); d.polygon([(x-w+2,69),(x-1,70-h+2),(x,69)],fill=GD[3])
            d.polygon([(x+w-2,70),(x+w+1,70-h*.5),(x+w+4,70)],fill=RK[2],outline=RK[0])
    if 10<=t<=13: star(ImageDraw.Draw(s),(m0[0],m0[1]-6),3+k+(t-10),GD[2])
    if 14<=t<=18:   # tieng mo go: ba vong am lan ve phia tru ban
        lay=Image.new('RGBA',(W_,H_)); ld=ImageDraw.Draw(lay)
        for j in range(3):
            u=(t-14)/4-j*.25
            if 0<=u<=1:
                x=78-u*40; y=32; r=4+u*6
                ld.arc([x-r,y-r,x+r,y+r],130,230,fill=GD[2],width=2); ld.arc([x-r-1,y-r,x+r-1,y+r],135,225,fill=GD[3],width=1)
        s.alpha_composite(lay)
    if 16<=t<=23:
        y=22-min(3,t-16)*2+((t//2)%2); sword(s,56,y,9+k*2)
        d=ImageDraw.Draw(s)
        ring(s,30,60,16+(t%3)*2+k*2,GD[2],190)
        for i in range(3+k): 
            u=((t-16)*.2+i/(3+k))%1; star(d,(10+i*(44/(3+k)),56-u*34),2,GD[2])
# ---- Phuong lua: bong lua hinh chim sa qua quai, de lai vung chay
def firebird(s,p,r,t,ang):
    c,si=math.cos(ang),math.sin(ang)
    P=lambda a,b:(p[0]+c*a-si*b, p[1]+si*a+c*b)
    f=(1,-1,.2,-.4)[t%4]
    m,md=mask()
    for sg in (-1,1):   # canh
        md.polygon([P(r*.5,sg*r*.4),P(-r*.4,sg*r*(1.9+f*.4)),P(-r*1.7,sg*r*(2.1+f*.5)),P(-r*1.0,sg*r*1.2),P(-r*1.5,sg*r*.9),P(-r*.6,sg*r*.3)],fill=255)
    circ(md,P(0,0),r*.75); circ(md,P(r*.9,0),r*.55)
    md.polygon([P(r*1.3,-r*.3),P(r*2.0,0),P(r*1.3,r*.3)],fill=255)
    for j,(L,o) in enumerate(((3.6,0),(2.8,.7),(2.8,-.7))):   # duoi
        md.polygon([P(-r*.3,-r*.35),P(-r*L,r*o+math.sin(t*1.9+j)*r*.35),P(-r*.3,r*.35)],fill=255)
    paint(s,m,FR); d=ImageDraw.Draw(s); q=P(r*1.0,-r*.15); d.rectangle([q[0]-1,q[1]-1,q[0],q[1]],fill=(60,8,8,255))
def path_ph(m0,u):
    a=m0; b=(46,40); c=(44,66); e=(6,52)
    v=1-u; return tuple(v**3*a[i]+3*v*v*u*b[i]+3*v*u*u*c[i]+u**3*e[i] for i in (0,1))
def fx_phoenix(s,k,t,m0):
    E=[(48,56),(30,62),(12,54)]; T=(15,17,19); d=ImageDraw.Draw(s)
    for i,e in enumerate(E):
        if t>=T[i]:
            lay=Image.new('RGBA',(W_,H_)); ld=ImageDraw.Draw(lay); R=9+k*3; a=150 if t<22 else 80
            ld.ellipse([e[0]-R,e[1]+5-R*.35,e[0]+R,e[1]+5+R*.35],fill=(220,70,20,a)); s.alpha_composite(lay); d=ImageDraw.Draw(s)
        creep(d,e[0],e[1],t in (T[i],T[i]+1))
        if t>=T[i]:
            fade=1 if t<21 else (24-t)/4
            for j in range(3+k):
                x=e[0]-8-k*2+j*(16+k*4)/(2+k); flame(s,x,e[1]+5-((j+t)%3),(2+k*.5+((j+t)%2))*fade)
            d=ImageDraw.Draw(s)
    if 10<=t<=12:
        for i in range(5+k*2):
            an=i*2*math.pi/(5+k*2)+t*.9; R=13-(t-10)*4+k; flame(s,m0[0]+R*math.cos(an),m0[1]+R*.7*math.sin(an),1.6+k*.3)
        blob(s,m0,2+(t-10)+k*.7,FR)
    if 13<=t<=20:
        u=(t-12)/8; p=path_ph(m0,u); q=path_ph(m0,min(1,u+.03)); q0=path_ph(m0,max(0,u-.03)); ang=math.atan2(q[1]-q0[1],q[0]-q0[0])
        for j in range(1,5):
            v=u-j*.07
            if v>0: w=path_ph(m0,v); flame(s,w[0],w[1]+2,(3.2+k*.6)*(1-j/6))
        firebird(s,p,4.4+k*1.2,t,ang)
# ---- Moc Tinh: vung re quang vong la xoay di va ve
def wheel(s,p,r,t):
    for i in range(3):
        an=t*1.9+i*2*math.pi/3
        m,md=mask(); c,si=math.cos(an),math.sin(an); P=lambda a,b:(p[0]+c*a-si*b,p[1]+si*a+c*b)
        md.polygon([P(0,0),P(r*.5,-r*.48),P(r*1.15,-r*.3),P(r*1.5,r*.22),P(r*.85,r*.38),P(r*.35,r*.22)],fill=255); paint(s,m,LF)
        ImageDraw.Draw(s).line([P(r*.25,0),P(r*1.2,r*.08)],fill=LF[3])
    blob(s,p,max(2,r*.34),[C('#2c1048'),C('#7a48c0'),C('#b488f4'),C('#f0e0ff')])
def path_mt(m0,u,k):
    th=u*2*math.pi; L=m0[0]-14
    return (m0[0]-(1-math.cos(th))/2*L, m0[1]+3-math.sin(th)*(17+k*2)+ (1-math.cos(th))/2*6)
def fx_leaf(s,k,t,m0):
    E=[(44,38),(16,54),(48,64)]; d=ImageDraw.Draw(s); r=7+k*2
    u=(t-13)/9
    pos=path_mt(m0,u,k) if 13<=t<=22 else None
    for e in E: creep(d,e[0],e[1],bool(pos) and math.hypot(pos[0]-e[0],pos[1]-e[1])<15)
    if 10<=t<=11: wheel(s,(m0[0]-2,m0[1]-2),r*(.5+(t-10)*.25),t); sparks(ImageDraw.Draw(s),m0[0],m0[1],(t-10)/4,6+k*2,12,LF,k)
    if 12<=t<=15 or t==23 or t==22:   # re vuon ra nem va bat lai
        tip={12:(m0[0]+2,m0[1]-12),13:(m0[0]-14,m0[1]-14),14:(m0[0]-18,m0[1]-6),15:(m0[0]-9,m0[1]+2),22:(m0[0]-12,m0[1]-1),23:(m0[0]-5,m0[1]+1)}[t]
        ctl=((m0[0]+tip[0])/2+2,min(m0[1],tip[1])-7)
        m,md=mask()
        for i in range(21):
            a=i/20; v=1-a; p=(v*v*m0[0]+2*a*v*ctl[0]+a*a*tip[0], v*v*m0[1]+2*a*v*ctl[1]+a*a*tip[1]); circ(md,p,(1.9+k*.3)*(1-a*.65))
        paint(s,m,RK)
        if t==12: wheel(s,tip,r*.85,t)
        d=ImageDraw.Draw(s)
        for a in (.35,.7): q=((1-a)**2*m0[0]+2*a*(1-a)*ctl[0]+a*a*tip[0], (1-a)**2*m0[1]+2*a*(1-a)*ctl[1]+a*a*tip[1]); leaf(s,(q[0],q[1]-2),t+a*5,2.4)
    if pos:
        d=ImageDraw.Draw(s)
        for j in range(1,7):
            v=u-j*.035
            if v>0:
                p=path_mt(m0,v,k)
                if j%2: leaf(s,(p[0]+math.sin(j*2+t)*3,p[1]+math.cos(j+t)*3),t+j,2.4-j*.2)
                else: d.point(p,fill=LF[3])
        wheel(s,pos,r,t)
    if t==23: wheel(s,(m0[0]-3,m0[1]),r*.6,t)
CFG={
 'trau':('bo',fx_bull,['Dạng 1 · Nghé húc đất','Dạng 2 · Sóng đất vàng','Dạng 3 · Mõ trâu thần'],[((25,40),47,10,0,0),((19,40),46,10,0,0),((18,40),46,10,0,0)]),
 'phuong':('ph',fx_phoenix,['Dạng 1 · Chim lửa non','Dạng 2 · Hỏa điểu','Dạng 3 · Phượng hoàng'],[((31,34),47,9,0,2),((11,26),47,8,1,2),((10,18),47,8,1,2)]),
 'moc':('mt',fx_leaf,['Dạng 1 · Lá non','Dạng 2 · Vòng lá','Dạng 3 · Đại mộc luân'],[((15,43),48,10,0,1),((12,42),48,12,0,1),((11,42),48,12,0,1)]),
}
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
import sys
for name in (sys.argv[1:] or CFG):
    key,fx,titles,forms=CFG[name]; frames=[]
    for t in range(24):
        S=Image.new('RGB',(700,3*416+4),(34,27,20)); d=ImageDraw.Draw(S)
        for k in range(3):
            mouth,cut,x0,side,amp=forms[k]; y=k*416
            d.text((12,y+18),titles[k],font=f,fill=(255,211,90),anchor='lm')
            s=Image.new('RGBA',(W_,H_),(63,107,52,255))
            b=list(body(f'{key}{k+1}.png',k,t,cut,x0,side,amp))
            if name=='trau':
                b[4]={10:3,11:4,12:5,13:-6,14:-7,15:-4,16:-2}.get(t,0); ov,ox,oy,ct,dx,dy=b
                ally_bo(s,k,t)
            m0=(70+mouth[0]+b[4],8+mouth[1]+b[5])
            put(s,b); fx(s,k,t,m0)
            S.paste(s.resize((700,380),0).convert('RGB'),(0,y+36))
        frames.append(S)
    frames[0].save(f'dong {name}.gif',save_all=True,append_images=frames[1:],duration=80,loop=0)
    ts={'trau':(12,15,17,20),'phuong':(11,15,18,21),'moc':(12,15,18,21)}[name]
    Wd=Image.new('RGB',(2800,1252))
    for i,t in enumerate(ts): Wd.paste(frames[t],(i*700,0))
    Wd.resize((1400,626)).save(f'ck_{name}.png')
