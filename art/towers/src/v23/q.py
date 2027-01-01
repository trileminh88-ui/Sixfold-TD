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

MG=[C('#2a0a40'),C('#a8249c'),C('#f0509c'),C('#ffe0a0')]
TG=[C('#6a1038'),C('#d83c78'),C('#ff7aac'),C('#ffd0e0')]
PS=[C('#123a2c'),C('#2f9060'),C('#5cd490'),C('#c8ffd8')]
BM=[C('#1a0c28'),C('#3c2a58'),C('#6a5490'),C('#b8a8e0')]
def blob(s,p,r,pal):
    m,md=mask(); circ(md,p,r); paint(s,m,pal)
# ---- Linh mieu: bung lua, cau lua ma
def fx_magic(s,k,t,m0,eyes):
    tg=(18,54); d=ImageDraw.Draw(s); creep(d,tg[0],tg[1],t in (19,20))
    if 9<=t<=16:   # tu cuong hoa: lua bao quanh chan
        for i in range(5+k*2):
            x=76+i*(52/(4+k*2)); u=((t-9)*.22+i*.37)%1; y=62-u*(20+k*6); r=(2.6+k*.4)*(1-u)
            m,md=mask(); circ(md,(x,y),r); md.polygon([(x-r,y),(x,y-r*2.6),(x+r,y)],fill=255); paint(s,m,MG)
    d=ImageDraw.Draw(s)
    if 10<=t<=15:
        for e in eyes: star(d,e,2+(t%2),MG[2])
    if 10<=t<=12: blob(s,m0,2+(t-10)*1.4+k,MG)
    if 13<=t<=18:   # sao choi lua: dau tron, duoi lien thuon nhon
        u=(t-12)/6
        def comet(r,lag,pal):
            m,md=mask(); L=[];R_=[]
            for i in range(13):
                v=max(0,u-lag*(1-i/12)); p=arc(m0,tg,v,8); w=r*(i/12)**.8; wob=math.sin(i*1.5-t*2.2)*(1-i/12)*2.2
                L.append((p[0],p[1]-w+wob)); R_.append((p[0],p[1]+w+wob))
            md.polygon(L+R_[::-1],fill=255); circ(md,arc(m0,tg,u,8),r); paint(s,m,pal)
        comet(4+k*1.1,.42,MG)
        p=arc(m0,tg,u,8); d=ImageDraw.Draw(s)
        for dx in (-2,1): d.rectangle([p[0]+dx,p[1]-2,p[0]+dx+1,p[1]],fill=(40,8,60,255))
    if 19<=t<=23:
        u=(t-19)/5; d=ImageDraw.Draw(s); ring(s,tg[0],tg[1]+4,7+u*(13+5*k),MG[2],int(255*(1-u)))
        for i in range(5+2*k):
            x=tg[0]+(i-(4+2*k)/2)*(4+u*2); y=tg[1]+4-u*10-(i%2)*4; r=(3+k*.6)*(1-u)
            if r>.8:
                m,md=mask(); circ(md,(x,y),r); md.polygon([(x-r,y),(x,y-r*3),(x+r,y)],fill=255); paint(s,m,MG)
# ---- Coc tia: luoi dai, may doc to dan
def fx_tongue(s,k,t,m0,eyes):
    tg=(20,54); hits=(3,10,17); n=sum(t>=h+2 for h in hits)
    d=ImageDraw.Draw(s); creep(d,tg[0],tg[1],any(t in (h+2,h+3) for h in hits))
    if n:   # may doc, moi phat rong them
        R=(8,13,19)[n-1]+k*2; lay=Image.new('RGBA',(W_,H_)); ld=ImageDraw.Draw(lay); fade=1 if t<22 else .5
        for i in range(9):
            an=i*2*math.pi/9+t*.12; x=tg[0]+math.cos(an)*R*.72; y=tg[1]+3+math.sin(an)*R*.36; r=R*.34+math.sin(t*.7+i)*1
            ld.ellipse([x-r,y-r,x+r,y+r],fill=(70,190,120,int(105*fade)))
        ld.ellipse([tg[0]-R*.8,tg[1]+3-R*.42,tg[0]+R*.8,tg[1]+3+R*.42],fill=(150,80,190,int(70*fade)))
        s.alpha_composite(lay); d=ImageDraw.Draw(s)
        ring(s,tg[0],tg[1]+4,R+1,PS[2],int(170*fade))
        for i in range(2+n*2):
            u=(t*.13+i*.29)%1; x=tg[0]+math.sin(i*2.4)*R*.8; y=tg[1]+4-u*(9+n*4); r=1+(i%2)
            d.ellipse([x-r,y-r,x+r,y+r],outline=PS[3] if u<.6 else PS[2])
    for h in hits:
        if h-1<=t<=h+5:
            e=(0,.18,.6,1,1,.55,.15)[t-h+1]
            if e>0:
                tip=lerp(m0,tg,e); ctl=((m0[0]+tip[0])/2,(m0[1]+tip[1])/2+(-11 if t<h+2 else 7))
                pts=[(( (1-u)**2)*m0[0]+2*u*(1-u)*ctl[0]+u*u*tip[0], ((1-u)**2)*m0[1]+2*u*(1-u)*ctl[1]+u*u*tip[1]) for u in [i/24 for i in range(25)]]
                m,md=mask()
                for i,p in enumerate(pts): circ(md,p,2.5+k*.4-i*.016)
                circ(md,tip,2.8+k*.6); paint(s,m,TG)
            d=ImageDraw.Draw(s)
            if t in (h+2,h+3): sparks(d,tg[0],tg[1],(t-h-1)/4,6+k*2,10+k*3,PS,h)
# ---- Hac Ho: hoa loi, tach hai qua con
def bomb(s,p,r,t):
    blob(s,p,r,BM); d=ImageDraw.Draw(s); d.line([(p[0],p[1]-r),(p[0]+2,p[1]-r-3)],fill=(216,168,90,255)); star(d,(p[0]+3,p[1]-r-4),2+(t%2),FR[2])
def boom(s,p,u,R,seed):
    if u<0 or u>=1: return
    d=ImageDraw.Draw(s)
    if u<.45:
        for i in range(8):
            an=i*math.pi/4+seed; blob(s,(p[0]+math.cos(an)*R*u,p[1]+math.sin(an)*R*u*.7),R*.34*(1-u*.4),FR)
        blob(s,p,R*.5*(1-u),[FR[2],FR[3],(255,255,255,255),(255,255,255,255)])
    else:
        for i in range(6):
            an=i*math.pi/3+seed; dust(s,p[0]+math.cos(an)*R*.5,p[1]+math.sin(an)*R*.3,u,R*.3)
    ring(s,p[0],p[1]+3,R*(.5+u),FR[3],int(240*(1-u)))
def fx_bomb(s,k,t,m0,eyes):
    tg=(34,54); a=(10,64); b=(52,62) ; d=ImageDraw.Draw(s)
    creep(d,a[0],a[1]-4,t in (22,23)); creep(d,b[0],b[1]-4,t in (22,23)); creep(d,tg[0],tg[1]-4,t in (17,18))
    if 10<=t<=12: bomb(s,(m0[0]-6,m0[1]),2.5+(t-10)*.9+k*.6,t)
    if 13<=t<=16: bomb(s,arc((m0[0]-6,m0[1]),tg,(t-12)/5,26),4+k*.8,t)
    if 17<=t<=20: boom(s,tg,(t-17)/4,12+k*4,0)
    if 18<=t<=20:
        for e in (a,b): bomb(s,arc(tg,e,(t-17)/4,14),2.4+k*.4,t)
    if 21<=t<=23:
        for i,e in enumerate((a,b)): boom(s,(e[0],e[1]-3),(t-21)/3.4,8+k*3,i+1)
# ---- Doi: dan doi con, quai yeu thi dong va do hon
def bat(s,p,t,i,col,big):
    d=ImageDraw.Draw(s); x,y=p; w=4+big; f=(2,-2,0,1)[(t+i)%4]
    for sg in (-1,1): d.polygon([(x+sg,y),(x+sg*w,y-f-1),(x+sg*(w-1),y+1),(x+sg*2,y+1)],fill=col[1],outline=col[0])
    d.ellipse([x-2,y-2,x+2,y+2],fill=col[1],outline=col[0]); d.point((x-1,y-1),fill=col[3]); d.point((x+1,y-1),fill=col[3])
def fx_bats(s,k,t,m0,eyes):
    tg=(22,52); hp=1 if t<14 else .75 if t<17 else .42 if t<20 else .12
    stage=0 if t<17 else 1 if t<20 else 2
    cols=[[C('#1c0c38'),C('#7c4cc8'),C('#b48cf4'),C('#fff0ff')],[C('#3a0830'),C('#b83c90'),C('#f078c0'),C('#ffffff')],[C('#3c0408'),C('#d82828'),C('#ff7060'),C('#fff4c0')]][stage]
    d=ImageDraw.Draw(s); creep(d,tg[0],tg[1],t in (14,17,20))
    d.rectangle([tg[0]-11,tg[1]-15,tg[0]+11,tg[1]-11],fill=(30,14,24,255)); d.rectangle([tg[0]-10,tg[1]-14,tg[0]-10+int(20*hp),tg[1]-12],fill=(90,220,90,255) if hp>.5 else (240,190,40,255) if hp>.2 else (235,60,50,255))
    if t in (9,10,11):
        for e in eyes: star(d,e,3+k,DK[2])
    n=(3+k, 5+k, 8+k)[stage]
    if stage==2: ring(s,tg[0],tg[1]+4,13+k*2+(t%2)*2,cols[2],170)
    for i in range(n):
        an=t*.9*(1 if i%2 else -1)+i*2*math.pi/n; R=12+k*1.5+(i%3)*2
        o=(tg[0]+R*math.cos(an),tg[1]+R*.6*math.sin(an))
        if 10<=t<14:
            u=min(1,max(0,(t-9)/5-i*.03))
            if u>0: bat(s,arc(m0,o,u,12-(i%4)*7),t,i,cols,k>1)
        elif t>=14: bat(s,o,t,i,cols,k>1)
    if t>=20: sparks(ImageDraw.Draw(s),tg[0],tg[1],(t-20)/4,8+2*k,14,cols,3)
CFG={
 'mieu':('meo',fx_magic,['Dạng 1 · Lửa ma','Dạng 2 · Quỷ hỏa','Dạng 3 · Ma vương hỏa'],[((32,38),45,8,0,1,((29,33),(37,33))),((19,35),42,10,1,2,((16,29),(23,29))),((30,29),44,10,0,1,((27,25),(35,25)))]),
 'coc':('coc',fx_tongue,['Dạng 1 · Lưỡi độc','Dạng 2 · Mây độc','Dạng 3 · Độc đế'],[((31,44),54,10,0,0,()),((32,38),53,10,0,0,()),((31,39),53,12,0,0,())]),
 'ho':('hh',fx_bomb,['Dạng 1 · Hỏa lôi','Dạng 2 · Hỏa lôi lớn','Dạng 3 · Thần công'],[((31,36),45,8,0,1,((28,28),(35,28))),((23,36),44,10,1,1,((19,30),(27,30))),((19,30),43,12,1,1,((15,24),(24,24)))]),
 'doi':('doi',fx_bats,['Dạng 1 · Đàn dơi nhỏ','Dạng 2 · Dơi vờn','Dạng 3 · Vạn dơi'],[((31,40),49,14,0,0,((28,36),(36,36))),((31,32),50,8,0,2,((28,29),(35,29))),((31,29),50,8,0,2,((28,26),(35,26)))]),
}
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
import sys
for name in (sys.argv[1:] or CFG):
    key,fx,titles,forms=CFG[name]; frames=[]
    for t in range(24):
        S=Image.new('RGB',(700,3*416+4),(34,27,20)); d=ImageDraw.Draw(S)
        for k in range(3):
            mouth,cut,x0,side,amp,eyes=forms[k]; y=k*416
            d.text((12,y+18),titles[k],font=f,fill=(255,211,90),anchor='lm')
            s=Image.new('RGBA',(W_,H_),(63,107,52,255))
            tt=t
            if name=='coc': tt={2:10,3:11,4:13,5:14,9:10,10:11,11:13,12:14,16:10,17:11,18:13,19:14}.get(t,t%8)
            b=body(f'{key}{k+1}.png',k,tt,cut,x0,side,amp)
            m0=(70+mouth[0]+b[4],8+mouth[1]+b[5]); ey=[(70+e[0]+b[4],8+e[1]+b[5]) for e in eyes]
            put(s,b); fx(s,k,t,m0,ey)
            S.paste(s.resize((700,380),0).convert('RGB'),(0,y+36))
        frames.append(S)
    frames[0].save(f'dong {name}.gif',save_all=True,append_images=frames[1:],duration=80,loop=0)
    ts={'mieu':(11,15,18,20),'coc':(5,12,19,22),'ho':(11,15,18,22),'doi':(12,15,18,21)}[name]
    Wd=Image.new('RGB',(2800,1252))
    for i,t in enumerate(ts): Wd.paste(frames[t],(i*700,0))
    Wd.resize((1400,626)).save(f'ck_{name}.png')
