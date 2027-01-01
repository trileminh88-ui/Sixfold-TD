exec(open('d4.py').read().split("R=[('Disease")[0])
DG=['#12243a','#1e3c5c','#30607c','#4c8c9c','#84c4bc']
JADE=['#0c3a34','#14604c','#1f8a6a','#3cbc8c','#8ce8b8']
BK=['#0a0810','#17121f','#281f34','#42344e','#6a5878']
GOLD=['#5a2c04','#94580a','#cc8c14','#f4bc2c','#fff07c']
BARK=['#24160c','#44281410'[:7],'#6a4420','#946830','#c09450']
def curve(a,p,r0,r1,ramp,bias=.16): return a.part(bez(p,r0,r1),ramp,bias=bias)
def eyeg(a,x,y,r,col):   # mat thu du
    a.part([ell(x,y,r+.4,r)],col,bias=.35); a.line((x,y-r+1),(x,y+r-1),OUT); a.px(x-1,y-1,'#ffffff')
def bachtri(k=2):   # chim tri trang
    a=Art(); ped2(a,GD[3],BL[3],24)
    for p,r in (([(40,38),(62,34),(66,50),(60,57)],4.6),([(40,36),(58,22),(64,34),(62,46)],4),([(39,34),(48,14),(60,16),(62,28)],3.4)):
        curve(a,p,r,.8,WH[1:]); curve(a,p,1,.3,BL[1:],.25)
        x,y=p[3]; a.part([ell(x,y,2,2.6)],BL[1:],bias=.3)
    for x in (29,38):
        a.part([cap(x,44,x,54,1.6,1.4)],RD[1:],bias=.2); a.line((x-4,55),(x+2,55),RD[3])
    a.part([ell(35,39,12,9,.25)],WH[1:],bias=.2)
    for i,(x,y) in enumerate([(52,30),(55,37),(54,44)]): curve(a,[(33,35),(42,30+i*3),(48,34+i*3),(x,y)],3.6-i*.4,.6,WH[1:],.1); a.line((44,33+i*4),(x-1,y),BL[2])
    curve(a,[(28,36),(20,32),(29,26),(23,19)],5.4,3.6,WH[1:],.22)
    hx,hy=22,17
    for p in ([(24,12),(28,3),(36,3),(40,8)],[(25,14),(33,8),(38,12),(44,12)]): curve(a,p,2,.5,BL[1:],.26)
    a.part([ell(hx,hy,7.8,7.4)],WH[1:],bias=.28); a.part([ell(hx-1,hy,4.6,4.2)],RD[1:],bias=.24)
    a.part([cap(hx-7,hy+1,hx-13,hy+5,2.4,.5)],GD[2:],bias=.2); eye(a,hx-2,hy,3)
    for x,y,r in [(8,42,3.4),(11,52,2.6),(54,6,3)]: crystal(a,x,y,r)
    return a
def vanganh(k=2):   # chim vang anh (Tam Cam)
    a=Art(); ped2(a,GD[3],MS[3],24)
    # canh dao
    curve(a,[(52,55),(60,36),(56,14),(36,8)],2.6,1.2,BR[1:])
    for x,y,ang in ((55,40,-.5),(58,28,.3),(46,9,-2.4),(40,10,1.9),(52,52,-2.9)): leafb(a,x,y,3.4,ang)
    for x,y in ((56,19),(37,7),(57,46)):
        for i in range(5):
            t=i*2*math.pi/5; a.part([ell(x+3*math.cos(t),y+3*math.sin(t),2.2,2.2)],PK[2:],bias=.3,rim=False)
        a.part([ell(x,y,1.6,1.6)],GD[3:],bias=.3,rim=False)
    for p in ([(38,40),(48,44),(50,52),(56,54)],[(37,43),(44,50),(44,54),(48,57)]): curve(a,p,4,1,BK[1:],.2); curve(a,p,1.6,.5,GOLD[2:],.2)
    for x in (25,33): a.part([cap(x,46,x,53,1.5)],BR[1:]); a.line((x-4,54),(x+2,54),BR[3])
    a.part([ell(29,39,12,11,.3)],GOLD,bias=.2)
    curve(a,[(27,36),(40,30),(44,40),(48,46)],6,1,GOLD,.08)
    for i in range(3): a.line((33+i*3,38+i),(40+i*3,44+i),BK[2])
    a.part([ell(23,26,9.6,9)],GOLD,bias=.28)
    curve(a,[(15,24),(21,22),(27,21),(35,23)],2.4,1,BK[1:],.24)
    a.part([cap(15,28,6,31,3,.6)],RD[2:],bias=.24); eye(a,20,25,3); cheek(a,22,30)
    curve(a,[(24,18),(24,12),(28,10),(32,12)],1.8,.5,GOLD,.25)
    spark(a,[(8,14),(12,44),(5,50)])
    return a
def hacho(k=2):   # Hac ho
    a=Art(); ped2(a,PU[3],TN[3],25)
    curve(a,[(48,40),(64,40),(64,16),(52,14)],4.2,3,BK,.24)
    for x,y in ((56,39),(60,32),(60,23),(55,16)): a.part([ell(x,y,3.2,1.6,-.5)],GOLD[2:],bias=.2,rim=False)
    for x,fx in ((47,50),(36,34)):
        a.part([cap(x,42,x+4,48,5.6,3.6),cap(x+4,48,fx,53,3.6,3)],BK,bias=.14); a.part([ell(fx-1,54,4.6,2.4)],BK,bias=.3)
    a.part([ell(40,38,14,10.4,.08)],BK,bias=.22)
    for x,y in ((36,30),(43,30),(49,33),(44,39),(50,41)): a.poly([(x-2,y-2),(x+3,y-2),(x,y+4),(x-3,y+9),(x-2,y+3)],GOLD[3])
    for x,fx in ((30,25),(22,13)): a.part([cap(x,40,fx,52,5,3.2)],BK,bias=.3); a.part([ell(fx-1,53,5,2.8)],BK,bias=.36); [a.line((fx+d,54),(fx+d-1,56),CR[4]) for d in (-4,-1,2)]
    for d in (-1,1): a.part([ell(23+d*10,16,4.6,4.6)],BK,bias=.26); a.part([ell(23+d*10,16,2.2,2.2)],PK[1:],rim=False)
    a.part([ell(23,27,13,11.4),cap(12,32,34,32,3.6)],BK,bias=.28)
    a.part([ell(20,34,8,5.4)],CR[1:],bias=.16)
    for d in (-1,1): eyeg(a,23+d*6-2,25,3,GD[2:]); curve(a,[(21+d*3,20),(21+d*6,18),(21+d*9,19),(21+d*11,22)],1.4,.4,CR[1:],.2)
    a.part([ell(18,30,2.6,1.8)],PK[1:],bias=.2)
    a.line((18,32),(18,35),OUT); a.line((14,36),(18,35),OUT); a.line((18,35),(22,36),OUT); a.px(15,37,'#ffffff'); a.px(21,37,'#ffffff')
    for i,(x,y) in enumerate([(20,17),(24,16),(28,18)]): a.line((x,y),(x,y+3-(i!=1)),TN[3])
    a.line((19,19),(29,19),TN[3])
    for i,x in enumerate((19,23,27)): a.poly([(x-1,16),(x+3,16),(x+1,21+(i==1))],GOLD[3])
    for d in (-1,1):
        for y in (27,31): a.poly([(23+d*13,y-1),(23+d*13,y+2),(23+d*7,y+1)],GOLD[3])
        a.line((23+d*6-6,21),(23+d*6+1,23) if d<0 else (23+d*6-6,21),OUT); a.line((23+d*6-2-3,21 if d>0 else 20),(23+d*6-2+3,20 if d>0 else 21),OUT)
    for x,y,r in ((6,48,3.6),(59,51,3),(55,55,2)): a.part([cap(x,y,x+1,y-r*1.6,r,.4)],PU[1:],bias=.3)
    spark(a,[(6,8),(45,8)],'#be90f8')
    return a
def ngutinh(k=2):   # Ngu Tinh: ca yeu than ran
    a=Art(); ped2(a,BL[3],RD[3],25)
    # duoi ca
    for p in ([(54,22),(58,10),(63,8),(62,4)],[(55,24),(60,22),(63,26),(62,32)]): curve(a,p,3.4,1,RD[1:],.2)
    H=curve(a,[(26,30),(34,58),(66,52),(55,23)],10,3.6,DG,.14)
    for i in range(1,8):
        t=i/8; u=1-t; x=u**3*26+3*u*u*t*34+3*u*t*t*66+t**3*55; y=u**3*30+3*u*u*t*58+3*u*t*t*52+t**3*23
        a.line((int(x-3),int(y-3)),(int(x),int(y)),DG[4]); a.line((int(x),int(y)),(int(x-3),int(y+3)),DG[4])
        curve(a,[(x,y-7+i*.4),(x+3,y-11+i*.4),(x+5,y-11+i*.4),(x+6,y-9+i*.5)],1.8,.4,RD[1:],.2) if 2<i<7 else None
    curve(a,[(24,40),(28,48),(40,52),(50,46)],3,1,CR[1:],.1)
    for p in ([(32,22),(44,8),(48,18),(46,26)],): curve(a,p,4,1,RD[1:],.2); a.line((36,20),(45,13),GD[3])
    a.part([ell(22,28,14,12.4)],DG,bias=.26)
    a.part([ell(15,39,11,5.4,-.25)],DG,bias=.18)                # ham duoi
    a.poly([(4,31),(24,33),(20,38),(8,40)],RD[0])
    for x,y,d in ((6,31,1),(10,32,1),(14,33,1),(18,33,1),(8,39,-1),(12,38,-1),(16,37,-1)): a.poly([(x,y),(x+3,y),(x+1,y+3*d)],CR[4])
    eyeg(a,19,22,4,GD[2:]); curve(a,[(13,16),(19,13),(25,15),(29,20)],2.4,1,RD[1:],.22)
    curve(a,[(9,28),(2,26),(2,16),(8,14)],1.4,.5,GD[2:],.2); curve(a,[(12,41),(8,46),(8,50),(12,52)],1.4,.5,GD[2:],.2)
    puff(a,10,8,3.4); puff(a,50,6,2.8)
    flame(a,10,36,6,4,-1)
    for x,y,r in ((5,52,2.6),(59,43,2.4),(34,6,2)): drop(a,x,y,r,BL[1:])
    return a
def bachxa(k=2):   # ran trang gieng Viet
    a=Art(); ped2(a,BL[3],MS[3],25)
    # thanh gieng da (dung yen)
    a.part([ell(32,50,21,6.4)],ST,bias=.08); a.part([ell(32,49,15,4)],DG[:3],rim=False)
    curve(a,[(44,46),(62,40),(60,26),(52,24)],4.6,1,WH[1:],.14)
    curve(a,[(22,48),(46,54),(52,40),(34,38)],6.4,6,WH[1:],.14)
    curve(a,[(34,38),(14,36),(44,28),(28,18)],6,4.6,WH[1:],.22)
    for x,y in ((28,50),(35,50),(42,46),(38,39),(30,36),(27,31),(31,27),(34,23)): a.line((x-1,y-1),(x+1,y+1),JADE[3]); a.line((x+1,y+1),(x+3,y-1),JADE[3])
    for d in ([(22,52),(28,54),(38,53),(45,48)],): a.line(d[0],d[1],MS[2])
    a.part([ell(23,15,10,8),ell(16,18,6,4.6)],WH[1:],bias=.28)
    curve(a,[(27,8),(33,2),(40,4),(42,10)],2.2,.6,JADE[1:],.24); curve(a,[(30,11),(36,9),(40,12),(42,17)],2,.5,JADE[1:],.24)
    eyeg(a,20,13,3,RD[2:]); a.line((10,21),(20,21),OUT); a.px(12,22,'#ffffff')
    a.line((10,19),(5,22),RD[3]); a.line((5,22),(2,21),RD[3]); a.line((5,22),(3,25),RD[3])
    a.part([ell(26,7,2.6,3)],JADE[2:],bias=.34); a.px(25,6,'#ffffff')
    for x,y,s in ((8,44,1),(56,14,1),(9,8,1)): a.part([ell(x,y,2.4,2.4)],JADE[2:],bias=.34); spark(a,[(x,y)],'#8ce8b8')
    for x in (12,24,40,52): a.line((x,52),(x,55),ST[0])
    return a
def trauvang(k=2):
    a=Art(); ped2(a,GD[3],RD[3],25)
    curve(a,[(50,32),(62,32),(60,44),(62,48)],1.8,1,GOLD,.2); a.part([ell(61,49,2.6,4)],BR[1:],bias=.16)
    for x,fx in ((48,50),(36,37)): a.part([cap(x,40,fx,52,5,3.6)],GOLD,bias=.02); a.part([ell(fx,54,3.8,2.2)],BR[1:],bias=.1)
    a.part([ell(40,36,15,12,.05)],GOLD,bias=.14); a.part([ell(34,30,10,9)],GOLD,bias=.18)
    for x,fx in ((43,43),(28,25)): a.part([cap(x,42,fx,52,5.2,3.8)],GOLD,bias=.2); a.part([ell(fx,54,4,2.2)],BR[1:],bias=.16)
    a.poly([(32,27),(43,27),(40,35),(36,38),(33,34)],RD[2]); a.line((32,27),(43,27),GD[3]); a.part([ell(37,39,1.6,1.8)],GD[2:],bias=.3)
    for x,y in ((49,33),(40,42),(52,40)): a.line((x-2,y),(x,y-2),GOLD[4]); a.line((x,y-2),(x+2,y),GOLD[4])
    for d in (-1,1):
        curve(a,[(21+d*7,20),(21+d*22,20),(21+d*22,8),(21+d*13,3)],3.8,.5,CR[1:],.18)
        a.part([ell(21+d*13.6,28,5,2.8,d*.4)],GOLD,bias=.14)
    a.part([ell(21,28,11,11)],GOLD,bias=.28)
    a.part([ell(19,37,10,6.4)],CR[1:],bias=.14)
    for d in (-1,1): a.part([ell(19+d*5,36,1.6,2)],BR[:3],rim=False); eye(a,21+d*5-1,26,3)
    curve(a,[(14,40),(14,47),(24,47),(24,40)],1.3,1.3,GD[2:],.3)
    a.line((15,40),(23,40),OUT)
    a.part([cap(21,18,21,22,1.6)],RD[2:],bias=.3)
    for x,y,r in ((6,50,3),(56,56,2)): a.part([ell(x,y,r*1.4,r)],BL[2:],bias=.3)
    spark(a,[(5,12),(57,14),(36,8),(8,36)])
    return a
def phuong(k=2):   # phuong hoang lua
    a=Art(); ped2(a,RD[3],MS[3],25)
    def feather(root,tip,r,col):
        x0,y0=root; x1,y1=tip; mx,my=(x0+x1)/2,(y0+y1)/2
        curve(a,[root,(mx,my-2),(x1,y1+5),tip],r,.6,col,.16)
    # canh: ba tang long, do - cam - vang
    for d,cx in ((-1,25),(1,37)):
        for tx,ty,col,r in ((24,18,FL[:4],5.6),(24,8,FL[:4],5.4),(18,2,FL[:4],5.2),(9,3,FL[:4],4.6)):
            feather((cx,36),(cx+d*tx,ty),r,col)
        for tx,ty,r in ((17,22,3.6),(15,14,3.6),(9,11,3)): feather((cx,37),(cx+d*tx,ty),r,GOLD[1:])
    # duoi dai co mat ngoc
    for p in (([(30,45),(20,52),(10,50),(6,41)]),([(34,45),(46,54),(56,50),(58,41)])):
        curve(a,p,4,1.6,FL[:4],.2); curve(a,p,1.4,.5,GOLD[2:],.25); x,y=p[3]
        a.part([ell(x,y,3.4,4)],GOLD[2:],bias=.2); a.part([ell(x,y,1.8,2.2)],MS[1:],bias=.3,rim=False)
    for x in (28,35): a.part([cap(x,46,x,53,1.6)],GOLD[1:]); a.line((x-3,54),(x+2,54),GOLD[3])
    a.part([ell(31,39,8.4,10)],FL[:4],bias=.24); a.part([ell(31,42,4.6,6)],GOLD[2:],bias=.14)
    curve(a,[(31,32),(26,28),(33,24),(30,19)],4.4,3.4,FL[:4],.26)
    for p in ([(32,13),(34,4),(42,4),(44,9)],[(34,15),(40,10),(44,14),(49,12)]): curve(a,p,2.2,.5,GOLD[2:],.25)
    a.part([ell(28,17,7.4,7)],FL[:4],bias=.32)
    a.part([cap(22,18,15,22,2.6,.5)],GOLD[2:],bias=.24); eye(a,26,16,3); cheek(a,28,21)
    spark(a,[(5,56),(59,56)],'#ff8424')
    return a
def moctinh(k=2):   # Moc Tinh: cay co thu thanh tinh
    a=Art(); ped2(a,PU[3],MS[3],25)
    for p,r in (([(27,44),(20,52),(12,50),(7,55)],3.6),([(37,44),(44,52),(52,50),(57,55)],3.6),([(30,46),(30,52),(24,54),(21,58)],3),([(34,46),(36,52),(42,54),(44,58)],3)): curve(a,p,r,1,BARK,.14)
    for x,y,r in ((15,15,9),(49,15,9),(32,9,10),(24,14,8),(41,13,8),(9,25,6),(55,25,6)):
        a.part([ell(x,y,r,r*.82)],MS,bias=.04)
    for x,y in ((11,12),(20,8),(30,4),(40,8),(52,11),(17,19),(47,19),(8,24),(56,23),(33,11)): leafb(a,x,y,2.8,-2.2+(x%3)*.5)
    a.part([cap(32,26,32,46,11,9)],BARK,bias=.18)
    for d in (-1,1):
        curve(a,[(32+d*9,32),(32+d*18,30),(32+d*22,34),(32+d*24,42)],3.4,1.6,BARK,.2)
        for dx in (-3,0,3): a.line((32+d*24,42),(32+d*24+dx,48),BARK[1])
        curve(a,[(32+d*5,22),(32+d*9,14),(32+d*14,16),(32+d*17,9)],2.4,.6,BARK,.2)
    for x,y0,y1 in ((25,36,50),(29,42,48),(39,40,49),(36,25,28)): a.line((x,y0),(x+1,y1),BARK[1])
    for d in (-1,1):
        a.part([ell(32+d*5,31,4,3.2,d*.35)],BK[:3],rim=False); a.part([ell(32+d*5,31.4,2,1.8)],GD[2:],bias=.4,rim=False)
        a.line((32+d*10,26),(32+d*2,29),BARK[0]); a.line((32+d*10,25),(32+d*2,28),BARK[4])
    a.poly([(24,38),(40,38),(36,44),(28,44)],BK[0])
    for x,y,d in ((26,38,1),(31,38,1),(36,38,1),(29,43,-1),(34,43,-1)): a.poly([(x,y),(x+3,y),(x+1,y+3*d)],BARK[4])
    for x,y,s in ((16,44,1),(47,40,.9),(13,28,.7)):
        a.part([cap(x,y,x,y+4*s,1.6*s)],CR[1:],bias=.3); a.part([ell(x,y,4.4*s,3*s)],PU[1:],bias=.3); a.px(x-1,y-1,'#ffffff'); a.px(x+2,y,'#ffffff')
    for x,y in ((5,40),(58,36),(54,6)): a.part([ell(x,y,2,2)],MS[3:],bias=.4)
    return a
ITEMS=[(bachtri,'Bạch Trĩ','thay Hạc · Ice'),(vanganh,'Vàng Anh','thay Hươu · Life'),(hacho,'Hắc Hổ','thay Tê tê · Gunpowder'),(ngutinh,'Ngư Tinh','thay Rái cá · Vapor'),
       (bachxa,'Bạch Xà giếng Việt','thay Chuồn chuồn · Well'),(trauvang,'Trâu Vàng','thay Trâu đồng · Blacksmith'),(phuong,'Phượng lửa','thay Tắc kè · Flame'),(moctinh,'Mộc Tinh','thay Nhím nấm · Mushroom')]
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; f=ImageFont.truetype(F,30); f2=ImageFont.truetype(F,22)
W=Image.new('RGB',(900,4*500+10),(34,27,20)); d=ImageDraw.Draw(W)
for i,(fn,name,sub) in enumerate(ITEMS):
    x=(i%2)*450+5; y=(i//2)*500+8
    art=fn(); xs=[p[0] for p in art.g]; ys=[p[1] for p in art.g]
    if min(xs)<1 or min(ys)<1 or max(xs)>62: print('CLIP',name,min(xs),min(ys),max(xs))
    art.save(f'm{i}'); im=Image.open(f'm{i}.png').convert('RGBA')
    d.rectangle((x,y,x+440,y+420),fill=(63,107,52)); b=im.resize((384,384),0); W.paste(b,(x+8,y+28),b)
    s=im.resize((60,60),Image.LANCZOS); W.paste(s,(x+378,y+355),s)
    d.text((x+220,y+443),name,font=f,fill=(255,211,90),anchor='mm'); d.text((x+220,y+476),sub,font=f2,fill=(243,232,210),anchor='mm')
W.save('mau tich co.png')
