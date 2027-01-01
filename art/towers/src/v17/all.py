exec(open('carp.py').read().split('for i,f in enumerate')[0])
import math
from PIL import Image,ImageDraw,ImageFont
PU=['#1c0c38','#361a66','#58309c','#8454d0','#be90f8']
HS=['#3a0a10','#6e140f','#a62414','#cc3a1a','#ec6a2c']
MS=['#103018','#1e5428','#2f8a34','#5cbc3c','#a8e45c']
BR=['#3a1c0c','#663414','#96541e','#c47e32','#eab05c']
EL=['#6a5a80','#9a8cae','#c8bcd6','#ece4f2','#ffffff']
OC=['#3a2008','#6a3e10','#9a6418','#c89030','#ecc060']
PK=['#8a3a58','#b85876','#e08098','#f8a8b8','#ffd4dc']
NG=['#3c3a2c','#6a6848','#9a9668','#c8c490','#eeeac0']
def ped(a,col,r=21):
    a.part([ell(32,58,r,5.4)],ST[:4],bias=-.1); a.part([ell(32,55.5,r,5.4)],ST[1:])
    for x in range(32-r+3,32+r-2):
        y=round(55.5+5.4*math.sqrt(max(0,1-((x+.5-32)/r)**2)))+1
        a.px(x,y,col)
def cheek(a,x,y): a.px(x,y,'#ff8aa0'); a.px(x+1,y,'#ff8aa0')
def eyes(a,x1,x2,y,r=3): eye(a,x1,y,r); eye(a,x2,y,r)
def spark(a,pts,c='#fff08c'):
    for x,y in pts:
        a.px(x,y,'#ffffff')
        for d in ((1,0),(-1,0),(0,1),(0,-1)): a.px(x+d[0],y+d[1],c)
# ---- VOI
def voi1():
    a=Art(); ped(a,GD[3],17)
    for x in (25,39): a.part([cap(x,46,x,53,4,4.4)],EL[1:])
    a.part([ell(32,45,10,8)],EL[1:])
    for s in (-1,1): a.part([ell(32+s*14,34,8,9,s*.3)],EL[1:]); a.part([ell(32+s*14,35,5,6,s*.3)],PK[2:],rim=False)
    a.part([ell(32,34,11,11)],EL[1:],bias=.1)
    a.part(bez([(32,39),(32,46),(34,50),(40,47)],3.6,2),EL[1:],bias=.1)
    for s in (-1,1): a.part([cap(32+s*4,42,32+s*6,45,1.4,.6)],GD[2:])
    eyes(a,26,38,34,3); cheek(a,20,39); cheek(a,43,39)
    a.part([ell(32,23,3,2.6)],GD[1:]); a.px(31,22,'#ffffff'); return a
def voi3():
    a=Art(); ped(a,GD[3],25)
    # may vang
    for x,y,r in [(11,50,6),(18,53,5),(53,50,6),(46,53,5)]: a.part([ell(x,y,r,r*.75)],GD[1:],bias=.1)
    for x in (22,42): a.part([cap(x,40,x,52,5.4,5.8)],EL[1:]); a.part([cap(x-4,50,x+4,50,1.8)],GD[1:])
    a.part([ell(32,38,15,11)],EL[1:])
    a.part([poly for poly in [ell(32,45,9,6)]],RD[1:]); a.part([cap(24,48,40,48,1.4)],GD[2:])
    for s in (-1,1): a.part([ell(32+s*19,22,11,13,s*.35)],EL[1:]); a.part([ell(32+s*20,23,7,9,s*.35)],PK[2:],rim=False)
    a.part([ell(32,23,14,13)],EL[1:],bias=.1)
    # chin nga
    for s in (-1,1):
        for (x0,y0,x1,y1,x2,y2) in [(7,31,16,35,21,29),(8,37,18,41,25,35),(7,43,16,49,24,45),(5,48,11,54,19,52)]:
            a.part(bez([(32+s*x0,y0),(32+s*(x0+5),y0+5),(32+s*x1+s*4,y1),(32+s*x2,y2)],2.5,.5),GD[1:],bias=.1)
    a.part(bez([(32,28),(32,40),(30,46),(38,46)],4.6,2.4),EL[1:],bias=.1)
    a.part(bez([(32,31),(32,38),(32,43),(32,45)],1.2,.6),GD[2:],bias=.2)
    eyes(a,25,39,23,4)
    a.poly([(23,12),(25,3),(29,8),(32,0),(35,8),(39,3),(41,12)],GD[3]); a.part([cap(23,12,41,12,2.2)],GD); a.part([ell(32,8,2.6,2.6)],RD[2:]); a.px(31,7,'#ffffff')
    spark(a,[(5,10),(59,8),(60,40)]); return a
# ---- CU
def cu1():
    a=Art(); ped(a,PU[4],17)
    for x,y in [(24,51),(28,54),(36,54),(40,51)]: a.part([cap(32,46,x,y-1,2)],CR[1:4])
    a.part([ell(32,40,13,13)],PU,bias=.1); a.part([ell(32,45,8,7)],CR[1:],rim=False)
    for s in (-1,1): a.part([cap(32+s*8,31,32+s*12,23,3.4,.8)],PU); a.part([ell(32+s*13,43,3.4,5.6,s*.5)],PU)
    eyes(a,26,38,37,4)
    a.poly([(29,42),(35,42),(32,46)],GD[3]); cheek(a,20,43); cheek(a,43,43)
    # vo trung
    a.part(bez([(19,48),(24,55),(40,55),(45,48)],3.6,3.6),CR[1:])
    for x in (21,27,33,39): a.poly([(x,49),(x+3,43+(x%4)),(x+6,49)],CR[3])
    return a
def cu3():
    a=Art(); ped(a,PU[4],23)
    for yy in range(0,30):
        for xx in range(8,56):
            if (xx-32)**2+(yy-14)**2<=196 and (xx-32)**2+(yy-8)**2>170: a.g[(xx,yy)]=GD[3] if yy<24 else GD[2]
    for s in (-1,1):
        for i,(x,y) in enumerate([(31,16),(30,26),(27,36),(22,44)]):
            a.part(bez([(32+s*10,36),(32+s*20,30),(32+s*x,y+8),(32+s*x,y)],6-i*.4,1),PU,bias=.12-i*.04)
            a.px(32+s*x,y+1,GD[4]); a.px(32+s*x,y+2,GD[3])
    a.part([ell(32,37,14,17)],PU,bias=.08); a.part([ell(32,45,9,10)],CR[1:],rim=False,bias=.05)
    for y in (42,46,50):
        for x in (27,32,37): a.px(x,y,PU[3]); a.px(x-1,y-1,PU[3]); a.px(x+1,y-1,PU[3])
    for s in (-1,1): a.part(bez([(32+s*5,26),(32+s*10,20),(32+s*13,16),(32+s*18,10)],4,.8),PU,bias=.1)
    a.part([ell(26,31,7.4,7.4)],CR[1:]); a.part([ell(38,31,7.4,7.4)],CR[1:])
    for x in (26,38): a.part([ell(x,31,5.6,5.6)],GD[2:],flat=1); eye(a,x,31,4)
    a.poly([(29,36),(35,36),(32,42)],GD[3]); a.line((32,37),(32,41),GD[1])
    a.part([ell(32,22,2.4,3)],BL[2:],bias=.2); a.px(31,21,'#ffffff')
    for x in (25,39): a.part([cap(x,53,x,55,2.6)],GD[1:])
    spark(a,[(6,12),(58,10),(53,50)],PU[4]); return a
# ---- NGUA
def ngua1():
    a=Art(); ped(a,RD[3],17)
    for x,f in [(25,0),(40,0),(29,1),(36,1)]:
        a.part([cap(x,43,x-1 if x<32 else x+1,53,2.6,2)],HS[1 if not f else 2:]); a.px(x-1 if x<32 else x+1,54,GD[3])
    a.part([ell(34,43,11,8)],HS,bias=.08)
    a.part(bez([(43,40),(50,34),(54,40),(50,47)],3.6,.8),GD[1:],bias=.1)
    a.part([ell(26,31,11,11)],HS,bias=.12); a.part([ell(20,37,7,5.4)],CR[1:],bias=.05)
    for s,x in ((-1,19),(1,33)): a.part([cap(x,24,x+s*3,16,3,.8)],HS,bias=.1)
    a.part(bez([(27,21),(34,19),(38,26),(36,36)],3.4,1),GD[1:],bias=.1); a.part([ell(25,21,3,3)],GD[2:])
    eyes(a,21,31,30,3); a.px(17,38,OUT); a.px(22,38,OUT); cheek(a,33,36); return a
def ngua3():
    a=Art(); ped(a,RD[3],24)
    # canh lua
    for i,(x,y) in enumerate([(62,6),(61,18),(57,28)]):
        a.part(bez([(40,32),(46,14+i*6),(54,18+i*5),(x,y)],5-i*.5,.8),RD[1:],bias=.15)
        a.part(bez([(42,32),(47,18+i*6),(54,21+i*5),(x-3,y+2)],2.2,.5),GD[2:],bias=.2)
    a.part(bez([(48,38),(62,34),(54,50),(62,50)],5,1),RD[1:],bias=.15); a.part(bez([(48,39),(57,38),(54,47),(59,47)],2.4,.6),GD[2:],bias=.2)
    for x,hx,hy in [(42,46,54),(48,50,52)]: a.part([cap(x,40,hx,hy,3.6,2.4)],HS); a.part([ell(hx,hy+1,3,2)],GD[2:])
    a.part(bez([(28,40),(18,40),(14,44),(16,49)],3.6,2.4),HS,bias=.1); a.part([ell(16,50,3,2)],GD[2:])
    a.part([cap(29,42,28,53,3.8,2.6)],HS,bias=.05); a.part([ell(28,54,3.2,2)],GD[2:])
    a.part([ell(39,38,13,10,-.25)],HS,bias=.08)
    a.part(bez([(34,36),(28,30),(25,24),(23,19)],8,6),HS,bias=.08)
    for p,r in [([(26,9),(40,2),(40,18),(48,22)],5),([(28,16),(40,16),(38,30),(46,34)],4.4),([(25,8),(32,-1),(44,3),(46,11)],3.6)]:
        a.part(bez(p,r,.8),RD[1:],bias=.18); a.part(bez(p,r*.45,.4),GD[2:],bias=.2)
    a.part([ell(21,18,10,10)],HS,bias=.14); a.part([ell(13,25,7,5.4,-.4)],HS,bias=.24)
    for x,ex in ((15,12),(27,30)): a.part([cap(x,11,ex,3,2.6,.8)],HS,bias=.1)
    a.part([cap(21,10,21,3,2,.6)],GD[2:]); a.poly([(18,12),(21,8),(24,12),(21,17)],CR[3])
    eyes(a,16,27,18,3); a.px(9,26,OUT); a.px(13,27,OUT); a.line((10,29),(17,29),OUT)
    a.part(bez([(28,40),(32,46),(44,47),(50,40)],2,2),GD[1:])
    spark(a,[(4,40),(8,8),(58,40)]); return a
# ---- GA
def ga1():
    a=Art(); ped(a,GD[2],16)
    for x in (27,37): a.part([cap(x,48,x,54,1.6)],GD[:4]); a.line((x-3,55),(x+3,55),GD[2])
    a.part([ell(32,39,14,13)],OC,bias=.24)
    for s in (-1,1): a.part([ell(32+s*13,41,4,6,s*.5)],OC,bias=.14)
    a.part(bez([(30,27),(28,20),(32,19),(33,25)],2.4,1),RD[1:]); a.part(bez([(34,27),(36,22),(39,23),(37,28)],2,1),RD[1:])
    eyes(a,26,38,36,3)
    a.poly([(28,41),(36,41),(32,46)],'#ff8a1c'); a.line((29,41),(35,41),'#ffc060'); cheek(a,20,42); cheek(a,43,42); return a
def ga3():
    a=Art(); ped(a,GD[2],23)
    cols=[BR,OC,BR,OC,GD,OC,BR,OC,BR]
    for i in range(9):
        t=math.pi*(1.05+i*.1125); x=32+30*math.cos(t); y=34+30*math.sin(t)
        a.part(bez([(32,38),(32+14*math.cos(t),30+14*math.sin(t)),(32+26*math.cos(t),30+26*math.sin(t)),(x,y)],2,3.4),cols[i][1:],bias=.1)
        a.part([ell(x,y,1.6,1.6)],GD[2:],bias=.2)
    for x in (25,39):
        a.part([cap(x,46,x,54,2.2)],GD[:4])
        for d in (-4,0,4): a.line((x,54),(x+d,56),GD[2])
        a.line((x+(3 if x>32 else -3),50),(x+(6 if x>32 else -6),48),CR[3])
    a.part([ell(32,40,14,11)],BR,bias=.12)
    for s in (-1,1): a.part(bez([(32+s*9,36),(32+s*18,36),(32+s*18,46),(32+s*13,50)],5,1),RD[1:])
    a.part(bez([(32,40),(32,34),(32,30),(32,24)],9,8),OC,bias=.2)
    for x in (26,29,32,35,38): a.part(bez([(x,32),(x,36),(x+(x-32)*.4,40),(x+(x-32)*.8,43)],1.8,.5),GD[2:],bias=.2)
    for x,y,r in [(27,11,3.6),(32,8,4.4),(37,11,3.6)]: a.part([ell(x,y,r,r+1)],RD[1:])
    a.part([ell(32,22,10,10)],OC,bias=.28)
    eyes(a,27,37,21,3)
    a.poly([(28,25),(36,25),(32,31)],'#ff8a1c'); a.line((29,25),(35,25),'#ffc060'); a.part([ell(29,30,1.6,2.6)],RD[1:]); a.part([ell(35,30,1.6,2.6)],RD[1:])
    a.line((23,17),(30,19),BR[0]); a.line((34,19),(41,17),BR[0]); spark(a,[(5,48),(59,48)]); return a
# ---- NGHE
def leaf(a,x,y,ang,r=4):
    a.part([ell(x,y,r,r*.55,ang)],MS[1:],bias=.15); a.line((round(x-math.cos(ang)*r*.6),round(y-math.sin(ang)*r*.6)),(round(x+math.cos(ang)*r*.6),round(y+math.sin(ang)*r*.6)),MS[4])
def nghe1():
    a=Art(); ped(a,MS[3],17)
    a.part(bez([(42,48),(52,46),(52,38),(47,37)],3,2),MS[1:])
    a.part([ell(34,46,10,8)],NG,bias=.08)
    for x in (27,39): a.part([cap(x,48,x,53,3,3.4)],NG,bias=.1)
    for x,y,r in [(18,34,5),(21,26,4.6),(43,34,5),(42,26,4.6),(23,42,4),(41,42,4)]: a.part([ell(x,y,r,r)],MS[1:])
    a.part([ell(31,34,11.4,11)],NG,bias=.14); a.part([ell(31,40,7,4.6)],CR[1:],rim=False)
    eyes(a,26,37,32,3); a.part([ell(31,38,2.4,1.8)],BR[1:]); a.line((28,42),(34,42),OUT); cheek(a,21,38); cheek(a,40,38)
    a.line((31,23),(31,19),MS[2]); leaf(a,27,18,.5); leaf(a,36,18,-.5); return a
def nghe2():
    a=Art(); ped(a,MS[3],20)
    for x,y,a_ in [(50,26,-.8),(55,32,-.3),(53,40,.4)]: pass
    a.part(bez([(44,48),(60,46),(60,30),(50,30)],4.4,3),MS[1:]); leaf(a,50,28,-.4,5); leaf(a,56,33,.9,4)
    a.part([ell(36,42,13,10)],NG,bias=.08)
    for x in (43,49): a.part([cap(x-2,44,x,53,4,3.6)],NG)
    for x in (23,35): a.part([cap(x,42,x,53,3.6,3.8)],NG,bias=.12); a.line((x-1,55),(x-1,56),OUT); a.line((x+1,55),(x+1,56),OUT)
    for x,y,r in [(15,30,6),(18,20,5.6),(27,15,5),(38,17,5),(44,25,5.6),(45,35,5),(18,39,5),(40,42,4.4)]: a.part([ell(x,y,r,r)],MS[1:],bias=.06)
    a.part([ell(29,29,13,12.4)],NG,bias=.14); a.part([ell(27,36,9,5.4)],CR[1:],rim=False)
    eyes(a,23,35,27,4); a.part([ell(28,33,3,2.2)],BR[1:]); a.poly([(22,38),(34,38),(28,41)],'#7a1a24'); a.px(24,39,'#ffffff'); a.px(32,39,'#ffffff')
    for s,x in ((-1,21),(1,36)): a.part(bez([(x,19),(x+s*3,13),(x+s*6,14),(x+s*7,9)],2,.7),BR[1:],bias=.15)
    return a
def nghe3():
    a=Art(); ped(a,MS[3],25)
    a.part(bez([(46,48),(66,48),(62,22),(50,24)],5,3),MS[1:]); 
    for x,y,t in [(58,20,-.6),(61,32,1.2),(50,20,.2),(60,42,1.6)]: leaf(a,x,y,t,5)
    a.part([ell(37,40,15,12)],NG,bias=.08)
    for x in (45,52): a.part([cap(x-3,42,x,53,5,4)],NG)
    for x in (21,36):
        a.part([cap(x,40,x,52,4.4,4.6)],NG,bias=.12); a.part([cap(x-3,50,x+3,50,1.6)],GD[1:])
        for d in (-2,0,2): a.px(x+d,56,OUT)
    for x,y,r in [(10,28,7),(12,16,7),(21,8,7),(34,7,7),(45,13,7),(49,25,7),(47,37,6),(11,39,6),(19,45,5),(40,45,5)]:
        a.part([ell(x,y,r,r)],MS[1:],bias=.02)
        a.px(int(x)-2,int(y)-3,MS[4]); a.px(int(x)-1,int(y)-3,MS[4])
    a.part([ell(29,27,15,14)],NG,bias=.14); a.part([ell(27,36,11,6.4)],CR[1:],rim=False)
    for s,x in ((-1,19),(1,39)): a.part(bez([(x,15),(x+s*2,6),(x+s*8,10),(x+s*9,1)],2.8,.7),GD[1:],bias=.1)
    eyes(a,22,36,25,4); a.line((17,19),(26,21),BR[1]); a.line((32,21),(41,19),BR[1])
    a.part([ell(28,32,4,2.8)],BR[1:]); a.poly([(20,37),(36,37),(28,43)],'#7a1a24')
    for x in (22,33): a.poly([(x,37),(x+2,37),(x+1,40)],'#ffffff')
    a.part([ell(28,16,2.6,3)],RD[2:],bias=.2); a.px(27,15,'#ffffff')
    a.part(bez([(18,40),(22,48),(36,48),(40,40)],1.8,1.8),GD[1:]); a.part([ell(29,47,2.6,2.6)],RD[2:])
    for x,y in [(10,50),(55,10),(8,6)]: leaf(a,x,y,.7,3)
    return a
# ---- sheet
for n,f in dict(v1=voi1,v3=voi3,o1=cu1,o3=cu3,h1=ngua1,h3=ngua3,g1=ga1,g3=ga3,n1=nghe1,n2=nghe2,n3=nghe3).items(): f().save(n)
def load(p):
    im=Image.open(p).convert('RGBA'); c=Image.new('RGBA',(64,64)); c.alpha_composite(im,((64-im.width)//2,64-im.height-(1 if im.height<64 else 0))); return c
T='../v14/tw/'
rows=[('Quang · Voi',['v1.png',T+'T0.png','v3.png']),('Ám · Cú',['o1.png',T+'T1.png','o3.png']),
 ('Thủy · Cá chép',['c1.png','c2.png','c3.png']),('Hỏa · Ngựa',['h1.png',T+'T3.png','h3.png']),
 ('Mộc · Nghê',['n1.png','n2.png','n3.png']),('Thổ · Gà',['g1.png',T+'T5.png','g3.png'])]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24)
W=Image.new('RGB',(900,6*298+40),(34,27,20)); d=ImageDraw.Draw(W)
for i,h in enumerate(['Dạng 1','Dạng 2','Dạng 3','Cỡ thật']): d.text(([130,400,670,848][i],20),h,font=f,fill=(243,232,210),anchor='mm')
for r,(n,fs) in enumerate(rows):
    y=40+r*298
    d.text((8,y+16),n,font=f,fill=(255,211,90),anchor='lm')
    for i,p in enumerate(fs):
        x=i*264; d.rectangle((x+3,y+34,x+263,y+294),fill=(63,107,52))
        b=load(p).resize((256,256),0); W.paste(b,(x+5,y+36),b)
    d.rectangle((798,y+34,897,y+294),fill=(63,107,52))
    for i,p in enumerate(fs):
        s=load(p).resize((60,60),Image.LANCZOS); W.paste(s,(818,y+50+i*80),s)
W.save('6 dong don.png')
