from helpers import *
from PIL import Image,ImageDraw,ImageFont
K='#180c24'
G=['#4a2204','#8a4a08','#c87c10','#f4b424','#ffe474']
WH=['#6a5a7a','#a89ab4','#ded4e2','#fbf6ee','#ffffff']
PU=['#221040','#43207a','#6a38b4','#9b6bd6','#d4b4ff']
FI=['#4a0c0c','#8c1c10','#cc3a18','#ef6b30','#ffae50']
GR=['#0c3a20','#1a6a30','#36a046','#72cc50','#c4f27c']
EA=['#3a2008','#6e4210','#a86c1c','#d89a34','#f8d070']
C={'k':K,'w':'#ffffff','g':'#ffcc34','t':'#3a1608'}
EYE=['tt.......','.ttttt...','..kkkttt.','.kwwgkkk.','kwwgkkggk','.kwgkkgk.','..kkkkk..']
def eyes(a,x1,x2,y):
    for x,fl in ((x1,False),(x2,True)):
        for j,row in enumerate(EYE):
            row=row[::-1] if fl else row
            for i,ch in enumerate(row):
                if ch in C: a.px(x+i,y+j,C[ch])
def base(a):
    a.part([ell(32,58,25,6)],G[:4],bias=-.08); a.part([ell(32,55,25,6)],G[1:],bias=.02)
    a.part([ell(32,53.5,21,4.4)],EA[1:4],rim=False)
    for x in (14,23,32,41,50): a.px(x,60,G[4]); a.px(x,61,G[3])
def cloud(a,x,y,r):
    a.part([ell(x,y,r,r*.62),ell(x-r*.8,y+1.4,r*.66,r*.46),ell(x+r*.8,y+1.4,r*.66,r*.46)],WH[1:],bias=.14)
def seal(a,x,y):
    a.part([ell(x,y,2.6,2.8)],RD[1:],bias=.3); a.px(x-1,y-1,'#ffffff')
def spark(a,pts):
    for x,y in pts:
        a.px(x,y,'#ffffff')
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)): a.px(x+dx,y+dy,G[4])
def both(fn):
    for m in (1,-1): fn(m,lambda x,m=m:32+m*(x-32))

def voi():   # voi chin nga
    a=Art(); base(a)
    a.part([ell(32,25,23,22)],G[1:4],bias=-.06); a.part([ell(32,25,19,18)],['#fff08c','#ffe474','#fff6b8'],rim=False)
    a.part([ell(32,42,15,12)],WH,bias=.02)
    def f(m,X):
        a.part([ell(X(12),26,10,13,m*.25)],WH,bias=.04)
        a.part([ell(X(12),27,6,9,m*.25)],['#b0486a','#e87c98','#ffb0bc'],rim=False,bias=.08)
        a.part([cap(X(22),46,X(21),53,5,4.6)],WH[1:],bias=.1); a.part([cap(X(18),52,X(25),52,1.8)],G[1:])
    both(f)
    a.part([ell(32,25,14,13)],WH,bias=.16)
    # chin nga: 4 moi ben + 1 giua tran
    def t(m,X):
        for p in [[(24,31),(17,33),(8,30),(5,21)],[(25,36),(18,41),(8,40),(2,33)],[(26,41),(21,48),(12,50),(5,45)],[(29,45),(29,53),(22,57),(17,52)]]:
            a.part(bez([(X(x),y) for x,y in p],2.5,.6),['#6a4818','#c89c50','#ffe8a8','#ffffff'],bias=.08)
    both(t)
    a.part(bez([(32,30),(32,44),(30,50),(38,48)],4.6,2.6),WH,bias=.14)
    for y in (36,40,44): a.line((30,y),(34,y),WH[1])
    a.poly([(21,14),(22,5),(27,10),(32,2),(37,10),(42,5),(43,14)],G[3])
    a.part([cap(22,14,42,14,2.2)],G[1:]); seal(a,32,11)
    for x,y in [(22,5),(32,2),(42,5)]: a.part([ell(x,y,1.6,1.6)],RD[2:])
    eyes(a,21,34,19)
    cloud(a,11,56,5.4); cloud(a,53,56,5.4); spark(a,[(5,8),(58,9),(3,49),(60,48)])
    return a

def cu():    # cu than trang khuyet
    a=Art(); base(a)
    a.part([ell(32,23,22,21)],G[1:],bias=.06); a.part([ell(32,19,17,17)],PU[:3],bias=-.05)
    def w(m,X):
        for p,r in [([(22,34),(8,30),(2,18),(3,5)],4.6),([(22,38),(8,40),(1,30),(0,19)],4),([(22,42),(10,48),(3,44),(1,35)],3.4),([(22,45),(14,52),(8,52),(5,48)],2.8)]:
            q=[(X(x),y) for x,y in p]
            a.part(bez(q,r,.8),PU,bias=.06); a.part([cap(q[3][0],q[3][1],q[3][0],q[3][1]+1,1.2)],G[2:])
        a.part(bez([(X(23),33),(X(12),28),(X(7),18),(X(6),9)],1.4,.5),G[2:])
    both(w)
    a.part([ell(32,38,13,15)],PU,bias=.1); a.part([ell(32,42,9,11)],WH[1:],rim=False,bias=.12)
    for y in (38,43,48):
        for x in (27,32,37): a.px(x,y,PU[2]); a.px(x-1,y-1,PU[2]); a.px(x+1,y-1,PU[2])
    def ear(m,X):
        a.part(bez([(X(23),20),(X(18),14),(X(17),8),(X(13),3)],4,.6),PU[1:],bias=.1)
        a.part(bez([(X(22),17),(X(19),12),(X(17),8),(X(14),5)],1.2,.4),G[2:])
        a.part([ell(X(26),25,8.6,8.6)],G[2:],bias=.1); a.part([ell(X(26),25,7,7)],WH[2:],rim=False,bias=.1)
        a.part([cap(X(26),52,X(26),55,2.4)],G[1:])
        for d in (-2,0,2): a.px(X(26)+d,57,G[1])
    both(ear)
    eyes(a,21,34,22)
    a.poly([(29,31),(35,31),(32,37)],G[3]); a.line((30,32),(32,36),G[4])
    # trang luoi liem tren dinh
    for y in range(0,17):
        for x in range(22,43):
            if (x-32)**2+(y-7)**2<=42 and (x-32)**2+(y-3.5)**2>36: a.px(x,y,G[4] if y>10 else '#ffffff')
    seal(a,32,18)
    cloud(a,13,57,5); cloud(a,51,57,5); spark(a,[(21,5),(44,4),(60,52),(3,55)])
    return a

def ngua():  # ngua chin hong mao
    a=Art(); base(a)
    # chin bom lua toa tron sau lung
    import math
    for i in range(9):
        t=math.radians(-200+i*27.5)
        ex,ey=34+29*math.cos(t),24+24*math.sin(t)
        mx,my=34+18*math.cos(t+.35),24+16*math.sin(t+.35)
        a.part(bez([(34,28),(34+9*math.cos(t),24+9*math.sin(t)),(mx,my),(ex,ey)],4.6,.6),RD[1:],bias=.08)
        a.part(bez([(34,27),(34+9*math.cos(t),23+9*math.sin(t)),(mx,my),(34+23*math.cos(t),24+19*math.sin(t))],1.8,.4),G[2:],rim=False)
    a.part([ell(35,43,13,10)],FI,bias=.05)
    for x0,x1 in [(41,43),(47,50)]:
        a.part([cap(x0,46,x1,53,3.4,2.6)],FI[1:]); a.part([cap(x1-2,54,x1+2,54,1.8)],G[1:])
    # chan truoc co len
    a.part(bez([(27,43),(16,40),(13,45),(15,50)],3.6,2.4),FI[1:],bias=.12); a.part([cap(13,50,17,50,2)],G[1:])
    a.part([cap(29,45,27,53,3.8,3)],FI[1:],bias=.1); a.part([cap(24,54,29,54,2)],G[1:])
    a.part([cap(30,42,28,28,8,7)],FI,bias=.1)
    a.part(bez([(19,39),(25,44),(34,44),(40,37)],2,2),G[1:],bias=.1); seal(a,28,43)
    def ear(x0,x1): a.part(bez([(x0,14),(x0-1,10),(x1,8),(x1,5)],3,.6),FI[1:],bias=.14)
    ear(21,17); ear(33,38)
    a.part([ell(27,21,11.4,10)],FI,bias=.18); a.part([ell(21,30,8.6,6)],FI[1:],bias=.22)
    a.poly([(26,11),(30,11),(28,25),(27,25)],'#fff0c0')
    seal(a,28,13)
    a.px(16,29,K); a.px(17,29,K); a.px(23,30,K); a.px(24,30,K); a.line((16,33),(25,34),K)
    eyes(a,17,30,17)
    cloud(a,11,56,5.6); cloud(a,52,56,6); spark(a,[(4,40),(60,42),(8,6),(57,4)])
    return a

def nghe():  # nghe than
    a=Art(); base(a)
    import math
    for i in range(13):
        t=math.radians(i*360/13-90)
        x,y=32+19*math.cos(t),25+18*math.sin(t)
        a.part(bez([(32,25),(32+12*math.cos(t),25+12*math.sin(t)),(x,y),(32+27*math.cos(t+.22),25+25*math.sin(t+.22))],6,.6),G[1:] if i%2 else GR[1:],bias=.06)
    a.part(bez([(44,46),(60,46),(62,30),(52,26)],5,1),GR[1:],bias=.1)
    a.part([ell(32,44,13,11)],GR,bias=.04)
    def f(m,X):
        a.part([ell(X(19),47,6,6.4)],GR[1:],bias=.08)
        a.part([cap(X(24),43,X(23),53,4.4,3.8)],GR[1:],bias=.16); a.part([cap(X(20),48,X(27),48,1.8)],G[1:])
        for d in (-3,0,3): a.line((X(23)+d,54),(X(23)+d,56),WH[3])
    both(f)
    a.part([ell(32,45,6,7)],WH[1:],rim=False,bias=.1)
    a.part(bez([(21,37),(27,44),(37,44),(43,37)],2,2),G[1:],bias=.14); seal(a,32,43)
    def h(m,X):
        a.part(bez([(X(25),17),(X(18),13),(X(18),6),(X(14),2)],2.8,.6),G[2:],bias=.14)
        a.part([cap(X(19),10,X(13),9,1.3,.6)],G[2:])
        a.part([ell(X(18),27,4,3,m*.5)],GR[1:],bias=.1)
    both(h)
    a.part([ell(32,25,14,12)],['#1a5a24','#3a9a3c','#68c84c','#a4e86c','#dcffa8'],bias=.18)
    a.part([ell(32,33,10,5.6)],WH[1:],bias=.16)
    a.part([ell(32,30,3.4,2.4)],G[1:4],bias=.2)
    a.poly([(25,34),(39,34),(36,38),(28,38)],'#6a0c18')
    for x in (26,37): a.px(x,34,'#ffffff'); a.px(x+1,34,'#ffffff'); a.px(x,35,'#ffffff')
    a.part([ell(32,37,3,1.6)],['#d8486a','#ff8ca0'],rim=False)
    eyes(a,21,34,20)
    seal(a,32,15)
    cloud(a,11,57,5.2); cloud(a,53,57,5.2); spark(a,[(3,6),(60,7),(3,45),(61,50)])
    return a

def ga():    # ga chin cua
    a=Art(); base(a)
    import math
    cols=[FI,G,RD]
    for i in range(9):
        t=math.radians(-190+i*25)
        ex,ey=32+29*math.cos(t),29+26*math.sin(t)
        a.part(bez([(32,40),(32+14*math.cos(t-.3),32+14*math.sin(t-.3)),(32+24*math.cos(t),29+22*math.sin(t)),(ex,ey)],3,3.4),cols[i%3][1:],bias=.06)
        a.part([ell(ex,ey,3.6,3.6)],G[2:],bias=.12); a.part([ell(ex,ey,1.6,1.6)],TE[1:],rim=False,bias=.15)
    a.part([ell(32,40,13,12)],EA,bias=.16)
    def w(m,X):
        a.part(bez([(X(22),34),(X(10),34),(X(8),46),(X(17),50)],5,1),G[1:],bias=.1)
        a.line((X(13),40),(X(17),46),G[1])
        a.part([cap(X(26),49,X(25),54,2.4,2)],G[1:4],bias=.1)
        for d in (-3,0,3): a.line((X(25),54),(X(25)+d,57),G[3])
    both(w)
    def cua(m,X):
        for y in (48,51,54): a.part(bez([(X(24),y),(X(21),y),(X(19),y-1),(X(18),y-3)],1.4,.4),['#8a6a40','#e8d8a0','#fffbe8'])
    both(cua)
    a.part([ell(32,45,7,7)],G[2:],rim=False,bias=.12)
    for y in (42,46,50):
        for x in (28,32,36): a.px(x,y,G[1]); a.px(x-1,y-1,G[1]); a.px(x+1,y-1,G[1])
    for x,y,r in [(24,11,4),(32,8,5),(40,11,4)]: a.part([ell(x,y,r,r+1)],RD[1:],bias=.14)
    a.part([ell(32,22,12.6,11)],EA[1:],bias=.24)
    a.part(bez([(22,14),(27,11),(37,11),(42,14)],1.8,1.8),G[2:]); seal(a,32,13)
    a.part([ell(28,33,2.4,3.8),ell(36,33,2.4,3.8)],RD[1:],bias=.1)
    a.poly([(28,26),(36,26),(32,33)],'#f87c28'); a.line((29,27),(35,27),'#ffc060')
    eyes(a,21,34,17)
    cloud(a,11,57,5); cloud(a,53,57,5); spark(a,[(4,52),(60,52),(8,4),(57,5)])
    return a

P=[('L','Voi chín ngà',voi),('D','Cú trăng',cu),('F','Ngựa chín hồng mao',ngua),('N','Nghê thần',nghe),('E','Gà chín cựa',ga)]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19)
W=Image.new('RGB',(900,1010),(34,27,20)); d=ImageDraw.Draw(W)
items=P+[('W','Long Thần (đã chốt)',None)]
for i,(k,n,fn) in enumerate(items):
    if fn: fn().save(k+'5'); im=Image.open(k+'5.png').convert('RGBA')
    else: im=Image.open('W5.png').convert('RGBA')
    x0=(i%3)*300; y0=(i//3)*505
    d.text((x0+150,y0+20),n,font=f,fill=(255,211,90),anchor='mm')
    d.rectangle((x0+4,y0+40,x0+296,y0+404),fill=(36,58,43)); b=im.resize((256,256),0); W.paste(b,(x0+22,y0+60),b)
    s3=Image.open(f'/home/claude/sixfold-td/game/src/sprites/{k}3.png').convert('RGBA')
    d.text((x0+62,y0+340),'dạng 3:',font=f,fill=(243,232,210),anchor='mm'); W.paste(s3,(x0+110,y0+330),s3)
    d.text((x0+62,y0+440),'pure:',font=f,fill=(243,232,210),anchor='mm'); W.paste(im,(x0+110,y0+420),im)
W.save('/home/claude/out/Tru pure 6 dong.png')

P=[('L','Voi chín ngà',voi),('D','Cú trăng',cu),('F','Ngựa chín hồng mao',ngua),('N','Nghê thần',nghe),('E','Gà chín cựa',ga)]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19)
W=Image.new('RGB',(900,1010),(34,27,20)); d=ImageDraw.Draw(W)
items=P+[('W','Long Thần (đã chốt)',None)]
for i,(k,n,fn) in enumerate(items):
    if fn: fn().save(k+'5'); im=Image.open(k+'5.png').convert('RGBA')
    else: im=Image.open('W5.png').convert('RGBA')
    x0=(i%3)*300; y0=(i//3)*505
    d.text((x0+150,y0+20),n,font=f,fill=(255,211,90),anchor='mm')
    d.rectangle((x0+4,y0+40,x0+296,y0+404),fill=(36,58,43)); b=im.resize((256,256),0); W.paste(b,(x0+22,y0+60),b)
    s3=Image.open(f'/home/claude/sixfold-td/game/src/sprites/{k}3.png').convert('RGBA')
    d.text((x0+62,y0+340),'dạng 3:',font=f,fill=(243,232,210),anchor='mm'); W.paste(s3,(x0+110,y0+330),s3)
    d.text((x0+62,y0+440),'pure:',font=f,fill=(243,232,210),anchor='mm'); W.paste(im,(x0+110,y0+420),im)
W.save('/home/claude/out/Tru pure 6 dong.png')
