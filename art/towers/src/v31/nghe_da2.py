exec(open('pure5.py').read().split('\nP=[')[0])
import math
OL=['#0e2014']*2
DA=['#1e3a28','#3c6444','#689468','#9cc08c','#d4e8bc']   # da phu reu
RE=['#0c3a16','#1c6a26','#3ca032','#7ccc48','#c4f080']
def ink(a,p,r0,r1,ramp,bias=.08):
    a.part(bez(p,r0+.8,r1+.6),OL,rim=False); a.part(bez(p,r0,r1),ramp,bias=bias)
def curl(a,cx,cy,r,col,d=1):
    for i in range(30):
        t=i*.3; q=r*(1-i/36)
        a.px(round(cx+d*q*math.cos(t)),round(cy+q*math.sin(t)),col)
def nghe():
    a=Art(); base(a)
    # bom dao lua day, toa rong
    for m in (1,-1):
        X=lambda x:32+m*(x-32)
        for p,r in [([(20,20),(8,18),(8,6),(13,1)],5.4),([(18,26),(4,28),(1,16),(3,9)],5.6),([(18,34),(4,40),(0,32),(1,22)],5.4),([(20,40),(10,50),(2,46),(1,37)],4.8)]:
            ink(a,[(X(x),y) for x,y in p],r,1,RE[1:])
            curl(a,X(p[1][0]+2),(p[0][1]+p[3][1])//2+3,2.4,RE[0],m)
    for p,r in [([(32,16),(28,8),(30,4),(32,0)],5),([(26,16),(20,10),(21,6),(22,3)],3.6),([(38,16),(44,10),(43,6),(42,3)],3.6)]:
        ink(a,p,r,.8,RE[1:])
    # hong hai ben
    for m in (1,-1):
        X=lambda x:32+m*(x-32)
        a.part([ell(X(15),48,9.4,8.4)],OL,rim=False); a.part([ell(X(15),48,8.4,7.4)],DA[1:],bias=.08); curl(a,X(13),48,5,DA[1],m)
    # nguc no
    a.part([ell(32,40,17,13)],OL,rim=False); a.part([ell(32,40,16,12)],DA[1:],bias=.14)
    # chan truoc to, chong
    for m in (1,-1):
        X=lambda x:32+m*(x-32)
        ink(a,[(X(20),36),(X(15),42),(X(20),46),(X(19),53)],6.4,4.6,DA[1:],.18)
        a.part([ell(X(18),54,8,4.2)],OL,rim=False); a.part([ell(X(18),54,7,3.4)],DA[2:],bias=.14)
        for d in (-4,-1,2): a.part([cap(X(18)+d,55,X(18)+d,57,.9)],['#fffbe8']*2,rim=False)
        a.part([cap(X(13),48,X(25),48,1.8)],G[1:],bias=.1)
    for y in (41,45,49): a.line((28,y),(36,y),DA[3]); a.line((29,y+1),(35,y+1),DA[1])
    # tai, sung
    for m in (1,-1):
        X=lambda x:32+m*(x-32)
        ink(a,[(X(20),16),(X(12),16),(X(10),12),(X(9),9)],3.6,1,DA[1:])
        ink(a,[(X(25),11),(X(21),8),(X(18),6),(X(17),1)],2.6,.7,G[2:],.14)
    # dau rat to
    a.part([ell(32,21,17,13.6)],OL,rim=False); a.part([ell(32,21,16,12.6)],DA[1:],bias=.22)
    for m,cx in ((1,23),(-1,41)):
        a.part([ell(cx,14,8,3.2,m*.32)],OL,rim=False); a.part([ell(cx,14,7,2.4,m*.32)],RE[2:],bias=.15); curl(a,cx-m*5,13,3,RE[0],m)
    # mui, mieng gam
    a.part([ell(32,31.6,15,8)],OL,rim=False); a.part([ell(32,31.6,14,7)],DA[2:],bias=.2)
    a.part([ell(32,26.6,5.6,3.4)],DA[1:4],bias=.18); a.rect(29,27,30,28,OL[0]); a.rect(34,27,35,28,OL[0])
    a.poly([(20,31),(25,32),(32,31),(39,32),(44,31),(40,38),(32,40),(24,38)],'#6a1018')
    for x in range(25,39,3): a.rect(x,32,x+1,33,'#ffffff')
    for m in (1,-1):
        x=32+m*10 - (1 if m>0 else 0)
        for y in range(32,37): a.px(x,y,'#ffffff'); a.px(x+1 if y<35 else x,y,'#ffffff')
        a.px(x,37,'#ffffff')
    a.part([ell(32,37.4,5,1.8)],['#d8486a','#ff8ca0'],rim=False)
    for m in (1,-1):
        curl(a,32+m*17,30,3.4,DA[1],m)
    # mat loi, may xech
    for x,m in ((24,1),(40,-1)):
        a.part([ell(x,20,5.2,4.8)],OL,rim=False); a.part([ell(x,20,4.4,4)],['#fff4cc','#ffffff'],rim=False)
        a.part([ell(x+.5*m,20.4,3,3)],['#c87c10','#ffcc34'],rim=False)
        a.rect(x-1,19,x,22,K) if m>0 else a.rect(x,19,x+1,22,K)
        a.px(x-1 if m>0 else x,19,'#ffffff')
        for i in range(-5,6): a.px(x+i,16+(i*m)//3,OL[0])
    seal(a,32,12)
    # luc lac
    ink(a,[(17,39),(24,44),(40,44),(47,39)],1.6,1.6,RD[2:]); a.part([ell(32,45,4,4)],G[1:],bias=.2); a.px(31,43,'#ffffff'); a.line((29,46),(35,46),G[0])
    cloud(a,6,58,4); cloud(a,58,58,4); spark(a,[(4,4),(59,5)])
    return a
nghe().save('N5da')
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
W=Image.new('RGB',(900,440),(34,27,20)); d=ImageDraw.Draw(W)
S='/home/claude/sixfold-td/game/src/sprites/'
for i,(n,p) in enumerate([('Dạng 3',S+'N3.png'),('Pure lúc nãy','N5da0.png'),('Pure mới','N5da.png')]):
    x=i*300; im=Image.open(p).convert('RGBA'); d.text((x+150,20),n,font=f,fill=(255,211,90),anchor='mm')
    d.rectangle((x+4,40,x+296,340),fill=(36,58,43)); b=im.resize((im.width*4,im.height*4),0); W.paste(b,(x+150-b.width//2,336-b.height),b)
    d.rectangle((x+4,350,x+296,436),fill=(36,58,43)); W.paste(im,(x+150-im.width//2,360),im)
W.save('/home/claude/out/Nghe pure.png')
