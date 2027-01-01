import math,random
from PIL import ImageFilter
exec(open('../v17/five.py').read().split("# hieu ung dat da duyet")[0])
W_,H_=160,80
IC=[C('#153a78'),C('#2c7cd0'),C('#78c8ff'),C('#eefaff')]
S='../v27/'
def load64(n): return Image.open(S+n+'.png').convert('RGBA')
def hero(s,im,t,dx,dy,cut=46):
    br=[0,0,-1,-1,-1,-1,0,0][t%8] if dy==0 else dy
    low=im.crop((0,cut,64,64)); top=im.crop((0,0,64,cut+4))
    s.alpha_composite(low,(86,10+cut))
    lay=Image.new('RGBA',(W_,H_+16)); lay.alpha_composite(top,(86+dx,10+br+8)); s.alpha_composite(lay.crop((0,8,W_,8+H_)))
def creep(s,x,y,hit=False,dy=0):
    d=ImageDraw.Draw(s)
    d.ellipse([x-7,y+5,x+7,y+9],fill=(30,60,30,255))
    c=(255,255,255,255) if hit else C('#c8341c')
    d.ellipse([x-7,y-7+dy,x+7,y+7+dy],fill=c,outline=C('#3a0c0c'))
    for ex in (-3,2): d.rectangle([x+ex,y-2+dy,x+ex+1,y+dy],fill=C('#240c10'))
    d.line([(x-4,y-5+dy),(x-1,y-4+dy)],fill=C('#ff8c6c'))
def seg(s,a,b,col,w,out=None):
    d=ImageDraw.Draw(s)
    if out: d.line([a,b],fill=out,width=w+2)
    d.line([a,b],fill=col,width=w)
MOUNT=[C('#2c1c10'),C('#6a4c30'),C('#58944c'),C('#c0e088')]
def cracks(s,x,y,u,R):
    d=ImageDraw.Draw(s)
    for i,a in enumerate((20,75,140,200,255,320)):
        r=R*min(1,u*2.2); an=math.radians(a)
        p1=(x+r*.5*math.cos(an)+2*(i%2),y+r*.22*math.sin(an)); p2=(x+r*math.cos(an),y+r*.42*math.sin(an))
        d.line([(x,y),p1,p2],fill=C('#2a1808'),width=2); d.point(p1,fill=FR[2])
# ---- Thanh Giong
def fx_giong(s,k,t,body):
    tg=[(20,62),(40,66),(58,60)]
    hit=13<=t<=16 or 18<=t<=20
    for i,p in enumerate(tg): creep(s,*p,hit and t%2==0,-3 if 18<=t<=19 else 0)
    body(-2 if 10<=t<=12 else (2 if 13<=t<=15 else 0), -3 if 16<=t<=18 else 0)
    hand=(100+2*k,38)
    if 11<=t<=17:
        tip,ctl={11:((112,4),(108,16)),12:((92,0),(104,10)),13:((50,20),(84,-4)),14:((40,58),(76,10)),15:((42,62),(74,26)),16:((60,50),(84,30)),17:((84,34),(94,34))}[t]
        pts=[]
        for i in range(31):
            u=i/30; v=1-u; pts.append((v*v*hand[0]+2*u*v*ctl[0]+u*u*tip[0],v*v*hand[1]+2*u*v*ctl[1]+u*u*tip[1]))
        d=ImageDraw.Draw(s); d.line(pts,fill=C('#1c4a1c'),width=4+k); d.line(pts,fill=C('#6cb02c'),width=2+k)
        for i in (7,14,21): d.line([(pts[i][0]-2,pts[i][1]),(pts[i][0]+2,pts[i][1])],fill=C('#d8ec70'))
        for i in (11,19,28): leaf(s,(pts[i][0]-3,pts[i][1]-3),.6+i,3)
    if t>=18:
        u=(t-18)/6
        cracks(s,40,66,u,30+8*k); ring(s,40,66,10+u*(34+10*k),FR[2],int(255*(1-u*.8)))
        for i,(x,y) in enumerate(((20,66),(40,70),(58,66),(30,60),(50,60))[:3+2*k]):
            H=(10+4*k)*math.sin(min(1,u*.9+.15)*math.pi)
            heat(s,lambda md,sc: flames(md,x,y,H*sc,4*sc,t*1.4+i),0)
        dust(s,40,68,u,30)
# ---- Son Tinh
def fx_sontinh(s,k,t,body):
    tg=[(18,62),(40,64),(62,60)] if k else [(28,62),(52,62)]
    up=0
    if 15<=t<=22: up=int(min(1,(t-14)/3)*(1 if t<20 else (23-t)/4)*(6+3*k))
    for p in tg: creep(s,p[0],p[1],t in (15,16),-up)
    body(1 if 13<=t<=16 else 0, -2 if 10<=t<=12 else (2 if 13<=t<=15 else 0))
    d=ImageDraw.Draw(s)
    gem=(92,14)
    if 10<=t<=14: star(d,gem,3+(t-10),LF[3]); ring(s,gem[0],gem[1],4+(14-t)*2,LF[2],220)
    if 13<=t<=14:
        for i in range(6):
            u=i/5; p=lerp(gem,(62,66),u*(t-12)/2); d.point(p,fill=LF[3]); d.point((p[0]+1,p[1]),fill=LF[2])
    if t>=14:
        for i,p in enumerate(tg):
            H=(12+5*k)*min(1,(t-13)/2.5)*(1 if t<21 else (24-t)/4)
            if H>2:
                x,y=p[0],p[1]+10
                d.polygon([(x-10,y),(x-3,y-H),(x+2,y-H*.75),(x+5,y-H*.9),(x+11,y)],fill=MOUNT[1],outline=MOUNT[0])
                d.polygon([(x-5,y-H*.65),(x-3,y-H),(x+2,y-H*.75),(x+5,y-H*.9),(x+7,y-H*.55),(x+2,y-H*.5)],fill=MOUNT[2])
    if 16<=t<=21:
        u=(t-16)/6
        for p in tg:
            for i in range(4):
                an=math.pi*(1.15+i*.23); R=7+u*14; x,y=p[0]+R*math.cos(an),p[1]-6+R*math.sin(an)+u*u*10
                d.polygon([(x,y-2),(x+3,y),(x,y+2)],fill=C('#c8d4e8'),outline=C('#3c4256'))
# ---- Than Gio
def tornado(s,x,y,h,wd,ph):
    d=ImageDraw.Draw(s)
    for i in range(int(h/3)):
        u=i/(h/3); w=wd*(.25+u*.8); yy=y-i*3; ox=math.sin(ph*1.7+i)*2
        if w<2: continue
        a0=int((ph*70+i*47)%360)
        d.arc([x+ox-w,yy-w*.34,x+ox+w,yy+w*.34],a0,a0+250,fill=C('#5c7ca8'),width=2)
        d.arc([x+ox-w+1,yy-w*.34,x+ox+w-1,yy+w*.34],a0+40,a0+170,fill=C('#f0f8ff'))
def fx_gio(s,k,t,body):
    tg=[(16,62),(36,64)]
    pos=116-(t-13)*10 if t>=13 else 120
    for p in tg:
        inside=t>=13 and abs(pos-p[0])<14
        creep(s,p[0]+(2 if inside and t%2 else 0),p[1],False,-7 if inside else 0)
    body(2 if 10<=t<=12 else (-3 if 13<=t<=15 else 0), 0)
    d=ImageDraw.Draw(s)
    if 11<=t<=15:
        for j in range(3): d.arc([70-j*6,18+j*4,104-j*6,56+j*4],110,250,fill=C('#c8e4ff'))
    if 13<=t<=23:
        x=max(12,116-(t-13)*10); g=min(1,(t-12)/3)*(1 if t<22 else .6)
        tornado(s,x,70,(26+10*k)*g,(9+4*k)*g,t)
        if k and t>=15: tornado(s,min(74,x+30),68,18*g,7*g,t+2)
        for i in range(3): leaf(s,(x+12*math.cos(t*1.3+i*2),58+8*math.sin(t*1.3+i*2)),t+i,2.4)
# ---- Thien Loi
def orb(s,p,r,t):
    d=ImageDraw.Draw(s); m,md=mask(); circ(md,p,r); paint(s,m,IC)
    for i in range(4):
        an=i*math.pi/2+t*1.9; a=(p[0]+math.cos(an)*r,p[1]+math.sin(an)*r); b=(p[0]+math.cos(an+.4)*(r+4),p[1]+math.sin(an+.4)*(r+4))
        d.line([a,b],fill=C('#c8f4ff'))
def fx_loi(s,k,t,body):
    c=(106,58); rx,ry=52,14
    on=10<=t<=23
    an=(t-12)/11*2*math.pi if t>=12 else 0
    orbs=[(c[0]+rx*math.cos(an+i*math.pi),c[1]+ry*math.sin(an+i*math.pi)) for i in (0,1)]
    tg=[(58,60),(34,66)]
    def back(front):
        if not on: return
        for i,p in enumerate(orbs):
            if (p[1]>=c[1])!=front: continue
            if t>=13:
                for j in range(1,7):
                    a2=an+i*math.pi-j*.14; q=(c[0]+rx*math.cos(a2),c[1]+ry*math.sin(a2))
                    ImageDraw.Draw(s).ellipse([q[0]-1,q[1]-1,q[0]+1,q[1]+1],fill=IC[2 if j<4 else 1])
            orb(s,p,(3+k)*min(1,(t-9)/3),t)
    for p in tg:
        near=on and any(abs(o[0]-p[0])<13 and abs(o[1]-p[1])<12 for o in orbs)
        creep(s,*p,near)
        if near: star(ImageDraw.Draw(s),(p[0],p[1]-11),4,IC[2])
    back(False); body(0,-2 if 10<=t<=12 else (1 if 13<=t<=14 else 0)); back(True)
# ---- Than Tru Troi
def fx_tru(s,k,t,body):
    tg=[(20,62),(42,64)]
    d=ImageDraw.Draw(s)
    if t>=16:
        u=min(1,(t-16)/3); R=(22+10*k)*u
        d.ellipse([32-R,68-R*.34,32+R,68+R*.34],fill=C('#5a4028'),outline=C('#2a1c10'))
        d.ellipse([32-R*.6,67-R*.18,32+R*.5,67+R*.18],fill=C('#7c5c38'))
        for i in range(4):
            bx=32+((i*17)%30-15)*u; by=67+(i%3)*2; r=1+(t+i)%3
            d.ellipse([bx-r,by-r,bx+r,by+r],outline=C('#a88458'))
    slow=2 if t>=17 else 0
    for i,p in enumerate(tg): creep(s,p[0],p[1]+slow,t in (16,17),0)
    body(-1 if 13<=t<=15 else 0, -3 if 10<=t<=12 else (4 if 13<=t<=14 else 0))
    if 13<=t<=16:
        u=(t-12)/4; p=arc((98,14),(32,60),u,24)
        r=8+2*k; x,y=p
        d.polygon([(x-r,y-r*.4),(x-r*.4,y-r*.7),(x+r*.8,y-r*.6),(x+r,y+r*.2),(x+r*.4,y+r*.7),(x-r*.8,y+r*.6)],fill=C('#c4d0e4'),outline=C('#24101c'))
        d.line([(x-r*.6,y-r*.4),(x+r*.5,y-r*.45)],fill=(255,255,255,255),width=2)
    if 16<=t<=21:
        u=(t-16)/6; dust(s,32,66,u,24+8*k); ring(s,32,68,10+u*30,RK[3],int(230*(1-u)))
        for i in range(5+2*k):
            an=math.pi*(1.05+i*.9/(4+2*k)); R=8+u*22; rock(s,(32+R*math.cos(an),62+R*.8*math.sin(an)+u*u*16),2.4,i+t)
# ---- Cao Lo
def fx_cao(s,k,t,body):
    far,near=(14,60),(66,60)
    creep(s,*far,t in (6,7)); creep(s,*near,t in (17,18,19))
    body(3 if t in (5,6,17,18) else (1 if t in (7,19) else 0),0)
    d=ImageDraw.Draw(s); m=(94,44)
    lanes=(-7,0,7) if k else (0,)
    def shot(tg,big,ts):
        for off in lanes:
            a=(m[0],m[1]+off*.8)
            if ts==0:
                seg(s,a,(tg[0],tg[1]+off*.4),LT[2 if big else 1],3 if big else 1,LT[0] if big else None)
                if big: d.line([a,(tg[0],tg[1]+off*.4)],fill=LT[3])
            elif ts==1:
                d.line([a,(tg[0],tg[1]+off*.4)],fill=LT[1 if big else 0])
        if ts<=2: star(d,(tg[0],tg[1]),(9 if big else 4)-ts*2,LT[1])
    if 3<=t<=4: star(d,m,2+t-3,LT[2])
    if 5<=t<=8: shot(far,False,t-5 if t<8 else 2)
    if 14<=t<=16: star(d,m,3+(t-14)*2,LT[1]); ring(s,m[0],m[1],3+(16-t)*3,LT[2],230)
    if 17<=t<=20: shot(near,True,max(0,t-18))
    if 18<=t<=23: sparks(d,near[0],near[1],(t-18)/6,12,18,LT,6); 
# ---- Lang Lieu
def cake(s,p,ang,r,round_=False):
    d=ImageDraw.Draw(s); x,y=p
    if round_: d.ellipse([x-r,y-r*.7,x+r,y+r*.7],fill=(255,255,255,255),outline=C('#8a94b0')); d.line([(x-r,y+r*.6),(x+r,y+r*.6)],fill=LF[2],width=2); return
    c,si=math.cos(ang),math.sin(ang)
    pts=[(x+(c*i-si*j)*r,y+(si*i+c*j)*r) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
    d.polygon(pts,fill=LF[1],outline=LF[0]); d.line([lerp(pts[0],pts[1],.5),lerp(pts[3],pts[2],.5)],fill=C('#ffe068')); d.line([lerp(pts[0],pts[3],.5),lerp(pts[1],pts[2],.5)],fill=C('#ffe068'))
def fx_lieu(s,k,t,body):
    throws=(0,8,13,17,20,22); tg=(30,62)
    hit=any(t==(a+5)%24 or t==(a+6)%24 for a in throws)
    creep(s,*tg,hit); creep(s,58,64,False)
    thr=any(t==a for a in throws)
    body(-3 if thr else 0, 1 if thr else 0)
    d=ImageDraw.Draw(s)
    H=5+ t*.5+3*k
    for i,x in enumerate((122,130)): heat(s,lambda md,sc: flames(md,x if k else x+2,70,H*sc*.6,3*sc,t*1.5+i),0)
    for n,a in enumerate(throws):
        v=(t-a)%24
        if v<5:
            p=arc((96,36),tg,(v+1)/5.5,14); cake(s,p,v*1.4,3.5+k*.8,k==1 and n%2==1)
        if v in (5,6):
            sparks(d,tg[0],tg[1],(v-5)/3,6+2*k,9,LF,8); star(d,(tg[0],tg[1]-6),4,C('#ffe068'))
CFG=[('giong','Thánh Gióng','g',fx_giong),('sontinh','Sơn Tinh','s',fx_sontinh),('gio','Thần Gió','gio',fx_gio),('loi','Thiên Lôi','loi',fx_loi),
     ('tru','Thần Trụ Trời','tru',fx_tru),('caolo','Cao Lỗ','cao',fx_cao),('lieu','Lang Liêu','lieu',fx_lieu)]
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
src=open('../v27/f.py').read().split("names=[")[0].replace("open('e.py')","open('../v27/e.py')").replace("    rock(a,rx-k*3,ry,rw,rh,1)\n","")
ns={}; exec(src,ns)
import os
for k in (0,1): ns['tru'](k).save(f'trunorock{k+1}')
def render(name,items):
    frames=[]
    for t in range(24):
        page=Image.new('RGB',(2*480+12,len(items)*276),(34,27,20)); d=ImageDraw.Draw(page)
        for r,(n,title,key,fx) in enumerate(items):
            for k in (0,1):
                s=Image.new('RGBA',(W_,H_),(63,107,52,255)); im=load64(f'{key}{k+1}')
                if key=='tru' and 13<=t<=20: im=Image.open(f'trunorock{k+1}.png').convert('RGBA')
                fx(s,k,t,lambda dx,dy,s=s,im=im: hero(s,im,t,dx,dy))
                x=k*492
                d.text((x+10,r*276+6),f'{title} · dạng {k+1}',font=F,fill=(255,211,90))
                page.paste(s.resize((480,240),0).convert('RGB'),(x,r*276+34))
        frames.append(page)
    frames[0].save(name+'.gif',save_all=True,append_images=frames[1:],duration=80,loop=0)
    ck=[3,6,11,14,17,20]
    W=Image.new('RGB',(frames[0].width*3,frames[0].height*2))
    for i,t in enumerate(ck): W.paste(frames[t],((i%3)*frames[0].width,(i//3)*frames[0].height))
    W.resize((W.width//2,W.height//2)).save('ck_'+name+'.png')
render('don danh 1',CFG[:4]); render('don danh 2',CFG[4:])
