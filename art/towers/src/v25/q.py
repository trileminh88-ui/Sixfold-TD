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

WT=[C('#123a78'),C('#2e82d0'),C('#74c4f4'),C('#eefaff')]
SM=[C('#4a6478'),C('#a8c4d4'),C('#dcecf4'),C('#ffffff')]
def blob(s,p,r,pal):
    m,md=mask(); circ(md,p,r); paint(s,m,pal)
def drop(s,p,r):
    m,md=mask(); circ(md,p,r); md.polygon([(p[0]-r,p[1]),(p[0],p[1]-r*2.2),(p[0]+r,p[1])],fill=255); paint(s,m,WT)
# ---- Ngu Tinh: vong hoi soi, du chan cot hoi
def fx_steam(s,k,t,m0):
    E=[(48,50),(30,64),(12,48)]; cx,cy=102,60; d=ImageDraw.Draw(s)
    R=lambda tt:min(96,20+(tt-12)*(12+k*1.5))
    for i,e in enumerate(E):
        hit=int(13+i*2); creep(d,e[0],e[1],t in (hit,hit+1,19+i%2,20+i%2))
    if 9<=t<=12:
        for i in range(4+k*2):
            u=((t-9)*.25+i*.31)%1; blob(s,(80+i*(44/(3+k*2)),62-u*16),(2.4+k*.4)*(1-u*.6),SM)
    if 13<=t<=20:
        rad=R(t); fade=1 if t<17 else max(0,(21-t)/4.5); lay=Image.new('RGBA',(W_,H_)); ld=ImageDraw.Draw(lay)
        n=30+k*4
        for layer,(col,dr) in enumerate((((96,150,184),1.2),((214,236,246),0),((255,255,255),-1.4))):
            for i in range(n):
                an=i*2*math.pi/n+t*.12; x=cx+math.cos(an)*rad; y=cy+math.sin(an)*rad*.42-layer
                r=max(1,2.6+k*.7+math.sin(i*2.7+t)*1.3+dr)
                ld.ellipse([x-r,y-r,x+r,y+r],fill=col+(int(235*fade),))
        s.alpha_composite(lay)
    if 18<=t<=23:
        for i,e in enumerate(E):
            u=(t-18-i*.7)/4.5
            if 0<=u<1:
                for j in range(4+k):
                    v=u-j*.08
                    if v>0: blob(s,(e[0]+math.sin(j*2.3+t)*2.5,e[1]-6-v*(22+k*7)-j),max(1,(4+k)*(1-v*.65)-j*.3),SM)
                if u<.35: ring(s,e[0],e[1]+5,8+u*20,SM[3],230); 
# ---- Rua Kim Quy: vung guom, cot nuoc hat quai len
def fx_toss(s,k,t,m0):
    tg=(28,58); d=ImageDraw.Draw(s)
    up={14:6,15:22,16:32,17:36,18:32,19:18,20:0}.get(t,0)
    creep(d,10,62,t in (21,22)); creep(d,52,64,t in (21,22))
    if 9<=t<=12: star(d,m0,2+(t-9)+k,WT[2])
    if 12<=t<=15:   # vet chem
        lay=Image.new('RGBA',(W_,H_)); ld=ImageDraw.Draw(lay); r=13+k*3; a0=150+(t-12)*35
        ld.arc([m0[0]-r,m0[1]-r,m0[0]+r,m0[1]+r],a0-85,a0,fill=(255,255,255,235),width=3)
        ld.arc([m0[0]-r+3,m0[1]-r+3,m0[0]+r-3,m0[1]+r-3],a0-70,a0-10,fill=(116,196,244,200),width=2); s.alpha_composite(lay); d=ImageDraw.Draw(s)
    if 13<=t<=19:
        h={13:8,14:20,15:34,16:38,17:36,18:26,19:12}[t]; w=5+k*2; top=tg[1]+6-h*(1 if k else .9)
        m,md=mask()
        md.polygon([(tg[0]-w*1.4,tg[1]+7),(tg[0]-w*.6,top+4),(tg[0]+w*.6,top+4),(tg[0]+w*1.4,tg[1]+7)],fill=255)
        for i in range(5): circ(md,(tg[0]-w+i*w*.5,top+3+((i+t)%2)*3),2.6+k*.6)
        for i in (-1,0,1): circ(md,(tg[0]+i*w*1.2,tg[1]+5-((i+t)%2)*2),3+k*.6)
        paint(s,m,[WT[0],WT[1],WT[2],WT[2]]); d=ImageDraw.Draw(s)
        for j,dx in enumerate((-.4,0,.4)):
            x=tg[0]+dx*w
            for y in range(int(top+6),int(tg[1]+5)):
                if (y+t*5+j*3)%9<5: d.point((x+dx*(y-top)*.25,y),fill=WT[3] if j!=2 else (160,216,250,255))
        for i in range(4+k*2):
            u=((t*.3+i*.23)%1); drop(s,(tg[0]+(-1 if i%2 else 1)*(w*.6+u*(6+k*3)),top+4+u*u*22-u*8),1.4+k*.2)
        d=ImageDraw.Draw(s)
    creep(d,tg[0],tg[1]-up,t in (14,15,21,22))
    if 20<=t<=23:
        u=(t-20)/4; ring(s,tg[0],tg[1]+6,10+u*(20+k*7),WT[2],int(255*(1-u*.8))); ring(s,tg[0],tg[1]+6,6+u*(12+k*5),WT[3],int(230*(1-u)))
        for i in range(8+k*3):
            an=math.pi*(1+(i+.5)/(8+k*3)); R=8+u*(16+k*5); drop(s,(tg[0]+math.cos(an)*R,tg[1]+2+math.sin(an)*R*(.9)+u*u*14),max(1,(2.2+k*.4)*(1-u*.5)))
# ---- Bach Xa: phun tia nuoc, gon nuoc lan sang tru ban
def under_well(s,k,t):
    al=load('../v25/ally.png'); cx,cy=102,66
    lay=Image.new('RGBA',(W_,H_)); ld=ImageDraw.Draw(lay)
    for j in range(3+k):
        u=((t-10)%24)/13-j*.16
        if 0<u<1:
            R=14+u*(64+k*8); a=int(255*(1-u*.65))
            ld.ellipse([cx-R,cy-R*.22,cx+R,cy+R*.22],outline=(46,130,208,a),width=2)
            ld.ellipse([cx-R+2,cy-R*.22+1,cx+R-2,cy+R*.22-1],outline=(200,236,255,a),width=1)
    s.alpha_composite(lay); s.alpha_composite(al.crop((4,0,64,64)),(0,10))
def fx_well(s,k,t,m0):
    tg=(64,63); d=ImageDraw.Draw(s)
    creep(d,tg[0],tg[1],t in (16,17,18,19))
    if 16<=t<=23:   # tru ban duoc tang toc: xoay nuoc + mui ten
        for i in range(3+k):
            u=((t-16)*.18+i/(3+k))%1; y=68-u*46; an=u*9+i*2
            x=32+math.cos(an)*(25-u*7); yy=y+math.sin(an)*4
            drop(s,(x,yy),1.6+k*.3)
        for i,x in enumerate((8,56)):
            y=34-(t-16)%4*3-i*3
            d.polygon([(x-4,y+3),(x,y-2),(x+4,y+3),(x,y+1)],fill=WT[3],outline=WT[1])
        d=ImageDraw.Draw(s)
    if 10<=t<=12: blob(s,m0,1.5+(t-10)+k*.6,WT)
    if 13<=t<=19:
        head=min(1,(t-12)/3); tail=max(0,(t-16)/4); m,md=mask()
        for i in range(41):
            u=i/40
            if tail<=u<=head:
                p=arc(m0,tg,u,14); circ(md,(p[0],p[1]+math.sin(u*16-t*2)*1.1),1.4+k*.5+u*.8)
        paint(s,m,WT)
    if 15<=t<=20:
        u=(t-15)/6; d=ImageDraw.Draw(s)
        for i in range(6+k*2):
            an=math.pi*(1+(i+.5)/(6+k*2)); R=5+u*(11+k*3); drop(s,(tg[0]+math.cos(an)*R,tg[1]+math.sin(an)*R+u*u*9),max(1,(1.9+k*.3)*(1-u*.6)))
CFG={
 'ngu':('nt',fx_steam,['Dạng 1 · Vòng hơi nhỏ','Dạng 2 · Hơi sôi','Dạng 3 · Đại hồng hơi'],[((32,48),48,8,1,3),((20,40),48,9,1,3),((20,40),48,11,1,3)]),
 'quy':('rq',fx_toss,['Dạng 1 · Tia nước hất','Dạng 2 · Cột nước','Dạng 3 · Thần kiếm'],[((20,32),46,10,0,0),((21,31),46,10,0,0),((9,33),48,10,0,0)]),
 'xa':('bx',fx_well,['Dạng 1 · Gầu nước','Dạng 2 · Giếng cổ','Dạng 3 · Bạch xà vương'],[((32,30),38,8,0,1),((18,26),38,8,0,1),((17,25),42,8,0,1)]),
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
            b=body(f'{key}{k+1}.png',k,t,cut,x0,side,amp)
            m0=(70+mouth[0]+b[4],8+mouth[1]+b[5])
            under_well(s,k,t) if name=='xa' else None
            put(s,b); fx(s,k,t,m0)
            S.paste(s.resize((700,380),0).convert('RGB'),(0,y+36))
        frames.append(S)
    frames[0].save(f'dong {name}.gif',save_all=True,append_images=frames[1:],duration=80,loop=0)
    ts={'ngu':(11,15,18,20),'quy':(13,16,19,21),'xa':(11,15,17,19)}[name]
    Wd=Image.new('RGB',(2800,1252))
    for i,t in enumerate(ts): Wd.paste(frames[t],(i*700,0))
    Wd.resize((1400,626)).save(f'ck_{name}.png')
