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
    # duoi dao lua dung sau lung
    for p,r in [([(44,48),(62,46),(64,24),(54,14)],4.4),([(46,46),(58,36),(50,26),(58,6)],3.2),([(48,48),(64,50),(66,36),(62,28)],2.8),([(42,44),(48,32),(42,24),(47,18)],2.4)]:
        ink(a,p,r,.6,RE[1:])
    # hong sau ngoi
    a.part([ell(42,45,11,10)],OL,rim=False); a.part([ell(42,45,10,9)],DA[1:],bias=.1); curl(a,42,45,6,DA[1])
    ink(a,[(42,52),(38,55),(35,55),(32,55)],3.4,2.6,DA[1:])
    # nguc uon
    ink(a,[(26,30),(22,40),(26,44),(30,46)],9,6,DA[1:],.16)
    # hai chan truoc thang
    for x in (17,28):
        ink(a,[(x+3,40),(x+1,46),(x,49),(x,54)],3.6,3,DA[1:],.18)
        a.part([ell(x,55,5,3)],OL,rim=False); a.part([ell(x,55,4,2.2)],DA[2:],bias=.15)
        for d in (-2,0,2): a.px(x+d,56,DA[0])
    for y in (36,40,44): a.line((23,y),(28,y),DA[3])
    curl(a,33,42,4.4,DA[1],-1)
    # bom dao lua quanh co
    for p in [[(30,20),(40,16),(44,24),(52,22)],[(30,24),(40,24),(42,34),(49,34)],[(28,28),(34,32),(34,38),(40,41)]]:
        ink(a,p,4,.6,RE[1:])
    # tai
    for x0,x1 in [(10,4),(32,40)]: ink(a,[(x0,16),(x1,12),(x1,8),(x1+(2 if x1<20 else -2),6)],3,.8,DA[1:])
    # sung ngan vang
    for x0,x1 in [(16,12),(27,32)]: ink(a,[(x0,11),(x0-1 if x1<x0 else x0+1,7),(x1,5),(x1,2)],2,.6,G[2:],.14)
    # dau to, vuong
    a.part([ell(21,21,13.6,11.6)],OL,rim=False); a.part([ell(21,21,12.6,10.6)],DA[1:],bias=.22)
    # long may xoan
    for s,cx in [(1,14),(-1,28)]:
        a.part([ell(cx,14.5,6,2.8,s*.15)],RE[2:],bias=.15); curl(a,cx-s*4,14,2.6,RE[0],s)
    # mui va mieng cuoi
    a.part([ell(21,30,12.4,7)],OL,rim=False); a.part([ell(21,30,11.4,6)],DA[2:],bias=.2)
    a.part([ell(21,26.6,4.4,2.8)],DA[1:4],bias=.18); a.px(19,27,OL[0]); a.px(23,27,OL[0])
    a.poly([(11,30),(15,31),(21,31),(27,31),(31,30),(27,35),(21,36),(15,35)],'#6a1018')
    for x in range(14,29,3): a.px(x,32,'#ffffff'); a.px(x+1,32,'#ffffff')
    for x in (13,29): a.px(x,31,'#ffffff'); a.px(x,32,'#ffffff'); a.px(x,33,'#ffffff')
    a.part([ell(21,34.4,4,1.4)],['#d8486a','#ff8ca0'],rim=False)
    curl(a,8,28,3,DA[1]); curl(a,34,28,3,DA[1],-1)
    # mat loi tron
    for x,s in ((15,1),(27,-1)):
        a.part([ell(x,20,4.6,4.4)],OL,rim=False); a.part([ell(x,20,3.8,3.6)],['#fff4cc','#ffffff'],rim=False)
        a.part([ell(x,20.4,2.4,2.4)],['#c87c10','#ffcc34'],rim=False)
        a.rect(x-1,19,x,21,K); a.px(x-1,19,'#ffffff')
    seal(a,21,12)
    # luc lac
    ink(a,[(12,37),(18,40),(26,40),(32,37)],1.4,1.4,RD[2:]); a.part([ell(22,41,3.4,3.4)],G[1:],bias=.2); a.px(21,40,'#ffffff'); a.line((20,42),(24,42),G[0])
    cloud(a,9,58,4.4); cloud(a,55,57,5); spark(a,[(4,44),(60,56),(6,4)])
    return a
nghe().save('N5da')
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
W=Image.new('RGB',(900,440),(34,27,20)); d=ImageDraw.Draw(W)
S='/home/claude/sixfold-td/game/src/sprites/'
for i,(n,p) in enumerate([('Dạng 3',S+'N3.png'),('Pure cũ','N5.png'),('Nghê đá đình','N5da.png')]):
    x=i*300; im=Image.open(p).convert('RGBA'); d.text((x+150,20),n,font=f,fill=(255,211,90),anchor='mm')
    d.rectangle((x+4,40,x+296,340),fill=(36,58,43)); b=im.resize((im.width*4,im.height*4),0); W.paste(b,(x+150-b.width//2,336-b.height),b)
    d.rectangle((x+4,350,x+296,436),fill=(36,58,43)); W.paste(im,(x+150-im.width//2,360),im)
W.save('/home/claude/out/Nghe pure.png')
