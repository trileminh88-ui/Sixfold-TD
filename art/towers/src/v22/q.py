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
# ---- Ho Tinh: ho hoa bay sang tru ban, hien phan than
def fx_trick(s,k,t,m0):
    d=ImageDraw.Draw(s); al=load('ally.png'); tg=(34,34)
    if 14<=t<=23:
        g=al.copy(); a=g.split()[3]
        tint=Image.new('RGBA',g.size,(150,100,240,255)); g=Image.blend(g,tint,.5); g.putalpha(a.point(lambda v:int(v*[0,.25,.45,.65,.75,.75,.6,.75,.45,.2][t-14])))
        off=min(1,(t-14)/4); s.alpha_composite(g,(int(2+(10+3*k)*off),int(8-(4+2*k)*off)))
    s.alpha_composite(al,(0,10)); d=ImageDraw.Draw(s)
    n=1+k
    for i in range(n+1):   # ho hoa luon vong quanh than
        an=t*math.pi/6+i*2*math.pi/(n+1); p=(104+26*math.cos(an),36+9*math.sin(an))
        if not 10<=t<=18: m,md=mask(); circ(md,p,2); md.polygon([(p[0]-2,p[1]),(p[0],p[1]-5),(p[0]+2,p[1])],fill=255); paint(s,m,PU_)
    if 10<=t<=12:
        m,md=mask(); circ(md,m0,(t-8)+k*.7); paint(s,m,PU_)
    if 13<=t<=16:
        u=(t-12)/4
        for j in range(n):
            p=arc(m0,tg,u,(14,-8,2)[j] if k else 12)
            for q in range(3):
                v=u-q*.09
                if v>0:
                    p=arc(m0,tg,v,(14,-8,2)[j] if k else 12); m,md=mask(); circ(md,p,3.4-q*.9+k*.4); paint(s,m,PU_)
    if 16<=t<=21: ring(s,34,66,14+(t-16)*5,PU_[2],int(255-(t-16)*40)); sparks(ImageDraw.Draw(s),34,40,(t-16)/6,8+3*k,18+3*k,PU_,2)
# ---- Bach Tri: hai dai bang xoan, no o cuoi
def fx_ice(s,k,t,m0):
    tg=(16,56); d=ImageDraw.Draw(s); creep(d,tg[0],tg[1],t in (18,19,20)); creep(d,40,60,t in (16,17))
    if 10<=t<=12: r=t-8+k; star(d,m0,r+3,IC[2]); m,md=mask(); circ(md,m0,r*.7); paint(s,m,IC)
    if 13<=t<=19:
        head=min(1,(t-12)/5); tail=max(0,(t-16)/4)
        for sg,col in ((1,IC),(-1,IC)):
            m,md=mask()
            for i in range(61):
                u=i/60
                if not tail<=u<=head: continue
                p=lerp(m0,tg,u); off=sg*math.sin(u*math.pi*3-t*1.2)*(4+2*k)*math.sin(min(1,u*1.2)*math.pi*.9+.15)
                circ(md,(p[0],p[1]+off),.9+u*(.6+k*.5))
            paint(s,m,col)
        p=lerp(m0,tg,head)
        if t<18: star(d,p,4+k*2,IC[2])
    if 18<=t<=23:
        u=(t-18)/6; ring(s,tg[0],tg[1]+5,8+u*(14+6*k),IC[2],int(255*(1-u)))
        for i in range(6+2*k):
            an=i*2*math.pi/(6+2*k); R=5+u*(11+4*k); x,y=tg[0]+R*math.cos(an),tg[1]-2+R*.8*math.sin(an); h=max(1,(4+k)*(1-u))
            d.polygon([(x,y-h),(x+h*.6,y),(x,y+h),(x-h*.6,y)],fill=IC[2],outline=IC[0])
# ---- Chim Lac: set nhay 3 lan
def zap(s,a,b,seed,w):
    d=ImageDraw.Draw(s); n=5; pts=[a]
    dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1
    for i in range(1,n):
        u=i/n; o=(4 if i%2 else -4)*(1 if seed%2 else -1)
        pts.append((a[0]+dx*u-dy/L*o, a[1]+dy*u+dx/L*o))
    pts.append(b)
    for col,wd in ((BT_[0],w+2),(BT_[2],w),(BT_[3],1)): d.line(pts,fill=col,width=wd)
def fx_bolt(s,k,t,m0):
    C3=[(48,54),(28,34),(10,60)]; d=ImageDraw.Draw(s)
    for i,c in enumerate(C3): creep(d,c[0],c[1],t in (13+i*2,14+i*2))
    if 10<=t<=12:
        for i in range(4+k):
            an=i*2*math.pi/(4+k)+t; zap(s,(m0[0]+9*math.cos(an),m0[1]+9*math.sin(an)),m0,i,1)
        d=ImageDraw.Draw(s); star(d,m0,t-7+k,BT_[2])
    chain=[m0]+C3
    for i in range(3):
        t0=13+i*2
        if t0<=t<=t0+3:
            zap(s,chain[i],chain[i+1],t+i,2+(k==2) if t<t0+2 else 1)
            star(ImageDraw.Draw(s),C3[i],(5+k*2+i) if t<t0+2 else 3,BT_[2])
    if 19<=t<=23: sparks(ImageDraw.Draw(s),10,58,(t-19)/5,8+3*k,10+4*k,BT_,4)
# ---- Ky Lan: ba phat lien tiep, da sang to dan
def fx_rock(s,k,t,m0):
    tg=(18,54); d=ImageDraw.Draw(s); creep(d,tg[0],tg[1],t in (7,14,15,22,23))
    for i,t0 in enumerate((2,9,17)):
        r=(2,3,4.4)[i]+k*.6
        if t0<=t<=t0+2:
            m,md=mask(); circ(md,m0,r*(t-t0+1)/3+1); paint(s,m,ST_); d=ImageDraw.Draw(s); star(d,m0,int(r)+2,ST_[2])
        if t0+3<=t<=t0+4:
            u=(t-t0-2)/3
            for q in range(3):
                v=u-q*.13
                if v>0:
                    p=arc(m0,tg,v,7); m,md=mask(); md.polygon([(p[0]+(r-q)*math.cos(t*1.7+j*math.pi/3),p[1]+(r-q)*math.sin(t*1.7+j*math.pi/3)) for j in range(6)],fill=255); paint(s,m,ST_)
        if t0+5<=t<=t0+6:
            u=(t-t0-5)/2; d=ImageDraw.Draw(s); star(d,tg,int(r*2)+2-int(u*4),ST_[2]); sparks(d,tg[0],tg[1],u+.15,5+i*3,5+i*4,ST_,5)
            if i==2: ring(s,tg[0],tg[1]+5,12+u*14,ST_[3],int(230*(1-u*.6)))
    d=ImageDraw.Draw(s)
    for i,t0 in enumerate((7,14,22)):   # 3 vach suc manh
        on=t>=t0
        d.rectangle([4+i*7,30-i*3,8+i*7,34],fill=ST_[2] if on else (40,60,30,255),outline=ST_[0])
# ---- Vang Anh: song am; ha du 3 thi no tim
def fx_song(s,k,t,m0):
    tg=(18,54); d=ImageDraw.Draw(s)
    if t<19: creep(d,tg[0],tg[1],t in (16,17,18))
    ang=math.atan2(tg[1]-m0[1],tg[0]-m0[0]); L=math.hypot(tg[0]-m0[0],tg[1]-m0[1])
    if 10<=t<=12:
        for i in range(2+k):
            x=m0[0]-6+i*7; y=m0[1]-8-(t-10)*2-(i%2)*3
            d.ellipse([x-2,y,x+1,y+2],fill=LT[2],outline=LT[0]); d.line([(x+1,y+1),(x+1,y-5),(x+4,y-3)],fill=LT[2])
    if 12<=t<=20:
        def crescent(ld,R,half,th,col):   # vanh trang khuyet, thon hai dau
            out=[];inn=[]
            for i in range(25):
                u=i/24*2-1; an=ang+u*half; w=th*(1-u*u)**.8
                out.append((m0[0]+(R+w*.5)*math.cos(an),m0[1]+(R+w*.5)*math.sin(an)))
                inn.append((m0[0]+(R-w*.5)*math.cos(an),m0[1]+(R-w*.5)*math.sin(an)))
            ld.polygon(out+inn[::-1],fill=col)
        lay=Image.new('RGBA',(W_,H_)); ld=ImageDraw.Draw(lay)
        for j in range(3+(k==2)):
            u=(t-12)/6-j*.2
            if not 0<u<=1.15: continue
            R=5+u*(L-5); half=math.radians(21+k*3)*(.75+.25*u); fade=1 if u<.8 else max(0,(1.15-u)/.35)
            th=2.6+k*.8
            col=(PKc[2],LT[1],LT[2],PKc[2])[j]
            crescent(ld,R-2.6,half*.86,th+2,col[:3]+(int(70*fade),))      # quang mo phia sau
            crescent(ld,R,half,th,col[:3]+(int(235*fade),))
            crescent(ld,R+th*.28,half*.62,1.3,(255,255,255,int(255*fade)))   # mep sang
        s.alpha_composite(lay); d=ImageDraw.Draw(s)
        # not nhac va canh hoa cuoi tren song
        for i in range(2+k):
            u=(t-12)/7-i*.14
            if not 0<u<1: continue
            an=ang+(-.42,.38,-.12,.2)[i]*(1+k*.1); R=6+u*(L-8)
            x=m0[0]+R*math.cos(an); y=m0[1]+R*math.sin(an)+math.sin(u*9+i*2)*2.5
            if i%2==0:
                d.ellipse([x-2,y,x+1,y+3],fill=LT[2],outline=LT[0]); d.line([(x+1,y+1),(x+1,y-5),(x+4,y-3)],fill=LT[3])
            else:
                c,si=math.cos(t*.9+i),math.sin(t*.9+i)
                d.polygon([(x+c*3,y+si*3),(x-si*1.8,y+c*1.8),(x-c*3,y-si*3),(x+si*1.8,y-c*1.8)],fill=PKc[3],outline=PKc[1])
    if 17<=t<=20: ring(s,tg[0],tg[1]+2,9+(t-17)*3,LT[2],int(230-(t-17)*55)); star(ImageDraw.Draw(s),(tg[0],tg[1]-8),4,LT[2])
    d=ImageDraw.Draw(s)
    if t>=19: sparks(d,tg[0],tg[1],(t-19)/5,10,12,LF,6)
    for i in range(3):   # dem 3 mang
        on = i<2 or t>=19
        x=4+i*8
        if on: heart(s,x+2,6,2.6)
        else: ImageDraw.Draw(s).ellipse([x,5,x+4,9],outline=PKc[1])
    if 19<=t<=23:
        y=40-(t-19)*8; heart(s,60,max(8,y),5+k); sparks(ImageDraw.Draw(s),60,max(8,y),(t-19)/5,8,11,PKc,0)
CFG={
 'ho':('fox',fx_trick,['Dạng 1 · Một hồ hỏa','Dạng 2 · Ba đuôi','Dạng 3 · Cửu vĩ phân thân'],[((32,45),50,9,0,1),((32,39),50,8,0,2),((32,38),50,8,0,2)]),
 'tri':('bt',fx_ice,['Dạng 1 · Xoắn băng nhỏ','Dạng 2 · Xoắn đôi','Dạng 3 · Đại xoắn băng'],[((33,38),49,10,0,1),((9,30),48,8,1,2),((9,21),47,8,1,2)]),
 'lac':('lac',fx_bolt,['Dạng 1 · Tia sét','Dạng 2 · Sét chuyền','Dạng 3 · Lôi vũ'],[((5,38),44,9,0,1),((4,24),41,10,1,1),((4,25),41,10,1,1)]),
 'lan':('lan',fx_rock,['Dạng 1 · Đá sáng','Dạng 2 · Dồn lực','Dạng 3 · Kim thạch'],[((32,17),46,10,0,1),((21,10),38,11,1,1),((20,7),36,11,1,1)]),
 'anh':('va',fx_song,['Dạng 1 · Tiếng hót','Dạng 2 · Sóng âm','Dạng 3 · Khúc hồi sinh'],[((30,33),49,10,0,1),((9,31),49,9,1,2),((32,27),49,9,0,3)]),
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
            tt=t if name!='lan' else (t%8 if t%8<2 else t%8)
            b=body(f'{key}{k+1}.png',k,t if name!='lan' else {2:10,3:11,4:12,5:13,9:10,10:11,11:12,12:13,17:10,18:11,19:12,20:13}.get(t,t%8),cut,x0,side,amp)
            m0=(70+mouth[0]+b[4],8+mouth[1]+b[5])
            put(s,b); fx(s,k,t,m0)
            S.paste(s.resize((700,380),0).convert('RGB'),(0,y+36))
        frames.append(S)
    frames[0].save(f'dong {name}.gif',save_all=True,append_images=frames[1:],duration=80,loop=0)
    ts=(11,14,17,20) if name!='lan' else (3,12,19,22)
    Wd=Image.new('RGB',(2800,1252))
    for i,t in enumerate(ts): Wd.paste(frames[t],(i*700,0))
    Wd.resize((1400,626)).save(f'ck_{name}.png')
