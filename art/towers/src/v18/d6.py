exec(open('d5.py').read().split("ITEMS=[")[0])
def P_(a,pts,c): a.poly([(int(round(x)),int(round(y))) for x,y in pts],c)
def edge(a,pts,c=OUT):
    for i in range(len(pts)): p,q=pts[i],pts[(i+1)%len(pts)]; a.line((int(round(p[0])),int(round(p[1]))),(int(round(q[0])),int(round(q[1]))),c)
def pl(a,pts,c):
    for p,q in zip(pts,pts[1:]): a.line((int(round(p[0])),int(round(p[1]))),(int(round(q[0])),int(round(q[1]))),c)
def bz(p,t):
    u=1-t; return tuple(u**3*p[0][k]+3*u*u*t*p[1][k]+3*u*t*t*p[2][k]+t**3*p[3][k] for k in (0,1))
BK=['#0b0810','#191320','#2a2134','#433550','#6e5a80']
OR=['#7a2c04','#b85008','#ee7c10','#ffa824','#ffd860']
def hacho():
    a=Art(); ped2(a,PU[3],TN[3],26)
    # duoi
    t=[(50,36),(63,36),(61,12),(50,12)]
    a.part(bez(t,4.2,2.8),BK[1:],bias=.22)
    for s in (.3,.5,.7,.88):
        x,y=bz(t,s); x2,y2=bz(t,s+.03); ang=math.atan2(y2-y,x2-x)+math.pi/2
        pl(a,[(x+3.4*math.cos(ang),y+3.4*math.sin(ang)),(x,y),(x-3.4*math.cos(ang),y-3.4*math.sin(ang))],OR[3])
    # chan xa
    for x,fx in ((44,43),(33,31)): a.part([cap(x,40,fx,53,4.4,3)],BK[:4],bias=0); a.part([ell(fx-1,54,3.6,2)],BK[:4])
    # than: mong cao, vai go
    body=a.part([ell(45,36,11,11),ell(36,37,13,9),ell(30,33,11,12)],BK[1:],bias=.2)
    for x0,y0,L,w in ((34,21,13,2.6),(40,26,12,2.4),(46,25,13,2.6),(52,28,11,2.2)):
        tri=[(x0-w,y0),(x0+w,y0),(x0-3,y0+L)]
        clip(a,body,lambda:(P_(a,tri,OR[2]),pl(a,[(x0-w,y0),(x0-3,y0+L)],OR[4])))
    # chan gan
    a.part(bez([(47,40),(58,44),(52,49),(49,53)],6,3.4),BK[1:],bias=.24); a.part([ell(47,54,5,2.4)],BK[1:],bias=.3)
    a.part(bez([(30,38),(27,48),(20,48),(12,53)],6,3.6),BK[1:],bias=.28); a.part([ell(11,54,5.4,2.6)],BK[1:],bias=.34)
    for fx in (11,47):
        for d in (-4,-1,2): a.line((fx+d,54),(fx+d-1,57),CR[4])
    pl(a,[(27,43),(22,45)],OR[3]); pl(a,[(24,47),(19,48)],OR[3]); pl(a,[(52,44),(47,43)],OR[3]); pl(a,[(54,48),(50,47)],OR[3])
    # dau
    hx,hy=20,27
    for d in (-1,1):
        a.part([ell(hx+d*10,hy-10,4.4,4.6)],BK[1:],bias=.24); a.part([ell(hx+d*10,hy-10,2,2.4)],OR[1:4],rim=False)
    for d in (-1,1):       # bom ma nhon
        for dy,L in ((-1,7),(4,7),(8,5)):
            P=[(hx+d*8,hy+dy-3),(hx+d*(11+L),hy+dy+1),(hx+d*8,hy+dy+3)]; P_(a,P,BK[2]); edge(a,P)
    a.part([ell(hx,hy,12.4,11)],BK[1:],bias=.28)
    for y,w in ((18,4),(21,3)): pl(a,[(hx-w,y),(hx+w,y)],OR[3])
    pl(a,[(hx,16),(hx,23)],OR[3]); pl(a,[(hx-7,17),(hx-5,20)],OR[2]); pl(a,[(hx+7,17),(hx+5,20)],OR[2])
    for d in (-1,1):
        pl(a,[(hx+d*13,hy),(hx+d*8,hy+1)],OR[3]); pl(a,[(hx+d*12,hy+4),(hx+d*8,hy+4)],OR[3])
        # mat xech + long may du
        eye_=[(hx+d*2,hy+1),(hx+d*5,hy-2),(hx+d*10,hy-3),(hx+d*7,hy+1)]
        P_(a,eye_,GD[3]); edge(a,eye_); a.line((hx+d*5,hy-1),(hx+d*5,hy),OUT); a.px(hx+d*4,hy-1,'#ffffff')
        brow=[(hx+d*1,hy-1),(hx+d*11,hy-7),(hx+d*10,hy-4),(hx+d*2,hy+1)]; P_(a,brow,CR[3]); pl(a,[brow[0],brow[1]],OUT)
    # mom gam
    a.part([ell(hx-4,hy+5,5,3.6),ell(hx+4,hy+5,5,3.6)],CR[1:],bias=.2)
    P_(a,[(hx-3,hy+2),(hx+3,hy+2),(hx,hy+5)],PK[1]); pl(a,[(hx-3,hy+2),(hx+3,hy+2)],OUT)
    mouth=[(hx-7,hy+7),(hx+7,hy+7),(hx+5,hy+14),(hx-5,hy+14)]
    P_(a,mouth,RD[0]); edge(a,mouth); P_(a,[(hx-3,hy+13),(hx+3,hy+13),(hx,hy+11)],PK[2])
    a.part([cap(hx-5,hy+15,hx+5,hy+15,1.8)],CR[1:],bias=.16)
    for x in (hx-6,hx+4): P_(a,[(x,hy+7),(x+2,hy+7),(x+1,hy+11)],'#ffffff')
    for x in (hx-4,hx+2): P_(a,[(x,hy+13),(x+2,hy+13),(x+1,hy+10)],'#ffffff')
    for d in (-1,1): pl(a,[(hx+d*7,hy+5),(hx+d*15,hy+8)],CR[4])
    # khoi thuoc phao
    for x,y,h,w in ((60,54,10,5),(5,43,8,4)):
        a.part(bez([(x,y),(x-w*.6,y-h*.4),(x+w*.6,y-h*.6),(x,y-h)],w*.6,.4),PU[1:],bias=.24)
    spark(a,[(5,9),(38,9),(59,46)],'#ffa824')
    return a
def phuong():
    a=Art(); ped2(a,RD[3],MS[3],25)
    # duoi: ba dai long uon song, co mat ngoc
    for t in ([(38,43),(54,44),(48,16),(59,9)],[(39,45),(60,50),(52,28),(61,27)],[(37,47),(44,60),(58,40),(58,49)]):
        a.part(bez(t,3.2,1.4),FL[:4],bias=.2); a.part(bez(t,1.2,.4),GD[2:],bias=.3,rim=False)
        x,y=t[3]; a.part([ell(x,y,3.6,4.2,.4)],GD[1:],bias=.16); a.part([ell(x,y,2,2.6,.4)],MS[1:],bias=.3,rim=False); a.px(int(x),int(y),'#123a1c'); a.px(int(x)-1,int(y)-1,'#ffffff')
    # canh sau
    back=[(22,34),(10,22),(5,8),(11,12),(12,5),(18,12),(21,7),(26,18),(30,33)]
    P_(a,back,FL[1]); 
    for tip in ((5,8),(12,5),(21,7)): pl(a,[(25,34),(tip[0]+2,tip[1]+4)],FL[0])
    edge(a,back)
    # chan
    for x,fx in ((27,24),(34,34)):
        a.part([cap(x,46,fx,53,1.6,1.3)],GD[:4]); pl(a,[(fx-4,55),(fx,53),(fx+3,55)],GD[2])
    a.part([ell(31,41,10.4,8.4,.45)],FL[1:],bias=.14); a.part([ell(27,43,6,5,.45)],GD[1:],bias=.1)
    # co chu S
    a.part(bez([(27,39),(17,33),(30,27),(22,19)],5.2,3.4),FL[1:],bias=.18)
    a.part(bez([(23,39),(17,33),(25,27),(20,21)],2,1.2),GD[1:],bias=.14,rim=False)
    # canh gan: mot khoi, mep long lon song
    wing=[(28,38),(30,25),(35,13),(44,3),(44,10),(52,7),(48,15),(56,15),(49,21),(55,24),(46,27),(50,33),(41,34),(42,41),(34,43)]
    P_(a,wing,FL[2])
    mid=[(30,38),(32,27),(37,17),(43,10),(42,18),(49,16),(43,23),(48,26),(41,29),(43,33),(35,37)]
    P_(a,mid,FL[3])
    inner=[(30,38),(32,29),(37,23),(36,30),(41,29),(36,35)]
    P_(a,inner,GD[3]); 
    for tip in ((43,5),(50,8),(54,15),(53,23),(48,32)): pl(a,[(31,38),((31+tip[0])/2+1,(38+tip[1])/2-2),tip],FL[0])
    pl(a,[(29,37),(31,25),(36,14),(43,5)],GD[4]); edge(a,wing)
    # dau + mao
    for t in ([(23,11),(26,2),(34,1),(36,6)],[(25,13),(32,7),(36,11),(39,9)],[(22,11),(20,5),(23,1),(28,2)]): a.part(bez(t,1.8,.5),GD[1:],bias=.3)
    a.part([ell(20,16,7,6.6)],FL[1:],bias=.24)
    beak=[(15,14),(8,16),(5,20),(8,21),(9,19),(15,20)]; P_(a,beak,GD[3]); edge(a,beak); pl(a,[(8,17),(14,16)],GD[4])
    eye(a,19,15,3); pl(a,[(15,11),(20,10),(25,12)],GD[4]); cheek(a,21,20)
    a.part(bez([(16,22),(12,25),(13,29),(16,28)],1.4,.5),RD[1:],bias=.3)
    flame(a,7,52,9,5); spark(a,[(6,38),(46,56),(60,40)],'#ffa824')
    return a
SEA=['#0c1a34','#153058','#1f4e78','#33788e','#64b0a8']
def ngutinh():
    a=Art(); ped2(a,BL[3],RD[3],27)
    def spikes(t,ss,r,L):
        for s in ss:
            x,y=bz(t,s); x2,y2=bz(t,s+.02); ang=math.atan2(y2-y,x2-x)
            nx,ny=math.sin(ang),-math.cos(ang); tx,ty=math.cos(ang),math.sin(ang)
            rr=r(s)
            P=[(x+nx*(rr-1)-tx*3,y+ny*(rr-1)-ty*3),(x+nx*(rr+L)+tx*1,y+ny*(rr+L)+ty*1),(x+nx*(rr-1)+tx*3,y+ny*(rr-1)+ty*3)]
            P_(a,P,FL[2]); pl(a,[P[0],P[1]],FL[4]); edge(a,P)
    # than + duoi vong ra sau
    t=[(36,40),(62,62),(68,28),(52,20)]
    fan=[(52,23),(41,16),(45,14),(41,5),(49,11),(52,2),(55,11),(62,5),(59,16),(63,18),(56,23)]
    P_(a,fan,FL[2]); 
    for tip in ((41,5),(52,2),(62,5),(41,16),(63,18)): pl(a,[(53,21),tip],FL[0])
    pl(a,[(53,20),(52,5)],FL[4]); edge(a,fan)
    spikes(t,(.34,.46,.58,.70,.82),lambda s:9.6-6.6*s,5)
    H=a.part(bez(t,9.6,3),SEA[1:],bias=.14)
    for i in range(3,15):
        s=i/16; x,y=bz(t,s); x2,y2=bz(t,s+.02); ang=math.atan2(y2-y,x2-x); rr=9.6-6.6*s
        for off in (-.35,.25):
            cx,cy=x-math.sin(ang)*rr*off,y+math.cos(ang)*rr*off
            clip(a,H,lambda:pl(a,[(cx-1,cy-2),(cx+1,cy),(cx-1,cy+2)],SEA[1]))
    # co
    neck=[(40,50),(48,36),(38,26),(26,25)]
    spikes(neck,(.3,.48,.66,.82),lambda s:9.4,6)
    N_=a.part(bez(neck,9,10),SEA[1:],bias=.18)
    for sx,sy in ((38,30),(43,33),(40,37),(45,40),(41,44),(36,27),(46,46),(34,33)):
        clip(a,N_,lambda:(pl(a,[(sx-2,sy-1),(sx,sy+1),(sx+2,sy-1)],SEA[1]),a.px(sx,sy-1,SEA[4])))
    for i in range(5):
        x,y=bz(neck,.1+i*.14); a.part([ell(x-6,y+3,4,2.4,-.6+i*.12)],CR[1:],bias=.16)
    # khoang mieng do rut
    P_(a,[(6,27),(30,25),(33,34),(26,40),(10,45)],RD[0])
    a.part([ell(24,34,6,4.6)],FL[1:],bias=.24,rim=False); a.part([ell(25,34,3,2.4)],GD[3:],bias=.3,rim=False)
    # ham duoi
    a.part(bez([(33,35),(27,44),(18,46),(9,45)],6.4,2.6),SEA[1:],bias=.16)
    for x,y in ((10,43),(15,43),(20,42),(25,40)): P_(a,[(x-1.6,y+1),(x+.4,y-5),(x+2.4,y+1)],CR[4]); pl(a,[(x-1.6,y+1),(x+.4,y-5),(x+2.4,y+1)],OUT)
    # sung / vay dau
    for P in ([(27,14),(42,7),(34,18)],[(31,21),(47,17),(35,27)],[(24,11),(31,1),(30,14)]):
        P_(a,P,FL[2]); pl(a,[P[0],P[1]],FL[4]); edge(a,P)
    # ham tren
    a.part(bez([(30,21),(22,15),(13,19),(6,23)],11,4.6),SEA[1:],bias=.24)
    pl(a,[(5,26),(14,27),(28,27)],OUT)
    for x,y,h in ((7,26,6),(13,27,5),(18,27,4),(23,27,4)): P_(a,[(x-1.6,y),(x+2.4,y),(x,y+h)],'#ffffff'); pl(a,[(x-1.6,y),(x,y+h),(x+2.4,y)],OUT)
    a.px(7,20,SEA[0]); a.px(8,20,SEA[0]); a.px(7,19,SEA[4])
    # mat + go long may
    e=[(15,19),(19,15),(27,14),(25,20),(19,22)]; P_(a,e,GD[3]); edge(a,e)
    pl(a,[(21,16),(21,20)],OUT); pl(a,[(22,16),(22,20)],OUT); a.px(18,18,'#ffffff')
    brow=[(13,18),(17,12),(31,8),(29,13),(19,16)]; P_(a,brow,SEA[2]); pl(a,[(13,18),(19,16),(29,13)],OUT); pl(a,[(15,14),(30,9)],SEA[4])
    for p in ([(8,25),(1,30),(2,40),(8,38)],[(24,43),(24,50),(16,50),(14,48)]): a.part(bez(p,1.4,.4),GD[2:],bias=.24)
    # song nuoc phia truoc
    for x,y,r in ((10,55,6),(24,57,5),(41,56,7),(55,55,6)):
        a.part([ell(x,y,r*1.4,r*.55)],BL[1:],bias=.1)
        a.part(bez([(x-r,y),(x-r*.4,y-r*1.1),(x+r*.7,y-r*.9),(x+r*.4,y-r*.25)],r*.42,.7),BL[1:],bias=.22)
        pl(a,[(x-r*.7,y-r*.5),(x-r*.1,y-r*.85),(x+r*.4,y-r*.75)],'#ffffff')
    puff(a,7,8,3.2); drop(a,60,45,2.6,BL[1:]); drop(a,5,51,1.8,BL[1:])
    return a
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; f=ImageFont.truetype(F,32)
W=Image.new('RGB',(600,3*590+6),(34,27,20)); d=ImageDraw.Draw(W)
for i,(fn,name,key) in enumerate([(hacho,'Hắc Hổ','h'),(phuong,'Phượng lửa','p'),(ngutinh,'Ngư Tinh','n')]):
    y=i*590+6; art=fn(); xs=[p[0] for p in art.g]; ys=[p[1] for p in art.g]
    if min(xs)<1 or min(ys)<1 or max(xs)>62: print('CLIP',name,min(xs),min(ys),max(xs))
    art.save(key); im=Image.open(f'{key}.png').convert('RGBA')
    d.rectangle((6,y,594,y+536),fill=(63,107,52)); b=im.resize((512,512),0); W.paste(b,(20,y+12),b)
    s=im.resize((60,60),Image.LANCZOS); W.paste(s,(528,y+470),s)
    d.text((300,y+562),name,font=f,fill=(255,211,90),anchor='mm')
W.save('ho phuong ngu tinh.png')
