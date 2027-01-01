exec(open('pure5.py').read().split('\nP=[')[0])
import math
OL=['#1c1008']*2
XA=['#0c2c20','#14503a','#1f7a54','#3ea870','#8ad49a']
def ink(a,p,r0,r1,ramp,bias=.08):
    a.part(bez(p,r0+.9,r1+.6),OL,rim=False); a.part(bez(p,r0,r1),ramp,bias=bias)
def ga():
    a=Art(); base(a)
    # duoi cong ru kieu Dong Ho
    for p,r,col in [([(38,34),(38,0),(60,0),(59,32)],3.8,XA[1:]),([(39,37),(46,8),(62,14),(58,44)],3.6,RD[1:]),
                    ([(39,40),(48,18),(61,30),(53,50)],3.4,XA[1:]),([(37,36),(34,8),(48,2),(52,20)],3,G[1:]),([(40,42),(48,32),(55,42),(48,52)],2.6,FI[1:])]:
        ink(a,p,r,.8,col)
    # than
    a.part([ell(31,40,15.6,12.6,-.18)],OL,rim=False)
    a.part([ell(31,40,14.6,11.6,-.18)],EA[1:],bias=.14)
    # canh: ba lop
    ink(a,[(24,35),(34,30),(44,36),(47,44)],5.6,1,G[1:])
    ink(a,[(26,40),(33,39),(40,43),(45,49)],3,.8,RD[1:])
    ink(a,[(25,44),(30,45),(35,48),(39,51)],2,.6,XA[1:])
    # xoay am duong
    for i in range(26):
        t=i*.34; r=.5+i*.17
        a.px(round(28+r*math.cos(t)),round(37+r*math.sin(t)),'#6e4210')
    # chan cao, cua moc ra sau
    for x in (22,34):
        a.part([cap(x,48,x,55,2.4,2.2)],OL,rim=False); a.part([cap(x,48,x,55,1.4,1.2)],G[2:])
        for d in (-4,0,3): a.line((x,55),(x+d,57),G[3])
        for y in (51,53):
            for dx,dy in [(2,0),(3,0),(4,-1),(5,-2)]: a.px(x+dx,y+dy,'#fffbe8'); a.px(x+dx,y+dy+1,'#1c1008')
    # co: long cuom
    ink(a,[(26,40),(20,34),(17,28),(19,20)],7.6,6,G[1:],.14)
    for x,y in [(25,30),(23,36),(29,34),(20,33)]: ink(a,[(x-4,y-7),(x-1,y-3),(x+1,y),(x+2,y+5)],1.8,.4,FI[2:])
    # mao
    for x,y,r in [(15,9,3),(20,6,4),(26,8,3.4),(29,12,2.4)]:
        a.part([ell(x,y,r+.9,r+1.4)],OL,rim=False); a.part([ell(x,y,r,r+.5)],RD[1:],bias=.14)
    a.part([ell(20,19,11,10)],OL,rim=False); a.part([ell(20,19,10,9)],EA[1:],bias=.24)
    a.part([ell(14,29,3.4,5)],OL,rim=False); a.part([ell(14,29,2.5,4)],RD[1:],bias=.14)
    a.poly([(12,18),(1,22),(12,25)],'#f87c28'); a.line((3,22),(11,21),'#ffc060'); a.line((3,23),(12,23),'#1c1008')
    # mat
    C2={'k':K,'w':'#ffffff','g':'#ffcc34','t':'#1c1008'}
    for j,row in enumerate(EYE):
        for i,ch in enumerate(row):
            if ch in C2: a.px(16+i,14+j,C2[ch])
    seal(a,23,11)
    cloud(a,10,57,5); cloud(a,54,57,5); spark(a,[(5,6),(60,56),(6,42)])
    return a
ga().save('E5dh')
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
W=Image.new('RGB',(900,440),(34,27,20)); d=ImageDraw.Draw(W)
S='/home/claude/sixfold-td/game/src/sprites/'
for i,(n,p) in enumerate([('Dạng 3',S+'E3.png'),('Pure cũ','E5.png'),('Pure Đông Hồ','E5dh.png')]):
    x=i*300; im=Image.open(p).convert('RGBA'); d.text((x+150,20),n,font=f,fill=(255,211,90),anchor='mm')
    d.rectangle((x+4,40,x+296,340),fill=(36,58,43)); b=im.resize((im.width*4,im.height*4),0); W.paste(b,(x+150-b.width//2,336-b.height),b)
    d.rectangle((x+4,350,x+296,436),fill=(36,58,43)); W.paste(im,(x+150-im.width//2,360),im)
W.save('/home/claude/out/Ga pure Dong Ho.png')
