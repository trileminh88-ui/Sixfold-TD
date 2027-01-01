from helpers import *
PE=['#0a3a48','#0f6a74','#18a896','#52e0b8','#c8ffe6']
def gold_base(a):
    a.part([ell(32,58,25,6)],GD[:4],bias=-.08); a.part([ell(32,55,25,6)],GD[1:],bias=.02)
    a.part([ell(32,53.5,21,4.4)],BL[1:4],rim=False)
    for x in (14,23,32,41,50): a.px(x,60,BL[3]); a.px(x,61,BL[4])
def cloud(a,x,y,r):
    a.part([ell(x,y,r,r*.62),ell(x-r*.8,y+1.4,r*.66,r*.46),ell(x+r*.8,y+1.4,r*.66,r*.46)],CR[1:],bias=.14)
def pearl(a,x,y):
    a.part([ell(x,y,5.4,5.4)],RD[1:],bias=.16); a.part([ell(x,y,3.4,3.4)],GD[2:],rim=False,bias=.25)
    a.px(x-2,y-2,'#ffffff'); a.px(x-1,y-2,'#ffffff')
    for dx,dy in [(-7,-3),(7,-4),(0,-8),(-6,5),(7,4)]: a.px(x+dx,y+dy,GD[4])
def form5():
    a=Art(); gold_base(a)
    G=['#4a2204','#8a4a08','#c87c10','#f4b424','#ffe474']
    # cot nuoc dang cao phia sau
    a.part([cap(47,53,47,34,7,4)],BL[1:],bias=.02)
    for x,y in [(45,37),(49,43),(44,48),(50,49)]: a.line((x,y),(x,y+4),BL[4])
    # duoi vut len goc phai
    a.part(bez([(44,30),(66,30),(62,8),(50,8)],4,1.6),G,bias=.04)
    a.part(bez([(51,8),(46,9),(46,2),(52,2)],2.4,.5),RD[1:],bias=.1)
    a.part(bez([(51,9),(52,15),(58,14),(60,10)],2,.4),RD[1:],bias=.1)
    # khuc than sau
    H=a.part(bez([(28,28),(34,18),(48,22),(46,32)],5,4.6),G,bias=.03)
    H.update(a.part(bez([(46,32),(44,44),(18,36),(16,48)],4.6,6),G,bias=.05))
    # khuc truoc, vong de
    H.update(a.part(bez([(16,48),(18,58),(44,55),(52,46)],6,3.6),G,bias=.08))
    H.update(a.part(bez([(52,46),(57,40),(62,46),(58,50)],3.4,1),G,bias=.08))
    # bung trang ngoc
    a.part(bez([(19,53),(26,57),(38,55),(47,50)],2.4,1.4),CR[1:],bias=.12)
    # vay lung do
    for x,y,dx,dy in [(47,23,6,-4),(50,31,6,0),(35,39,3,-6),(13,45,-7,-3)]:
        a.part(bez([(x,y+2),(x+dx*.4,y+dy*.4+1),(x+dx*.8,y+dy*.7),(x+dx,y+dy)],2.6,.3),RD[1:],bias=.1)
    for x,y in [(38,24),(43,28),(45,38),(30,41),(22,43),(36,53),(44,50),(56,20),(57,26)]:
        a.px(x,y,G[1]); a.px(x+1,y+1,G[1]); a.px(x+2,y,G[1])
    # bom va sung
    for p,r in [([(28,16),(40,8),(36,22),(44,18)],3.4),([(28,22),(40,20),(34,32),(42,34)],3),([(9,24),(1,24),(5,34),(1,36)],2.6)]:
        a.part(bez(p,r,.4),PE[1:],bias=.08)
    a.part(bez([(14,12),(9,8),(8,4),(10,1)],2.4,1),CR[1:]); a.part([cap(9,6,3,4,1.3,.7)],CR[1:])
    a.part(bez([(26,11),(31,8),(33,4),(32,1)],2.4,1),CR[1:]); a.part([cap(32,6,39,3,1.3,.7)],CR[1:])
    # dau
    a.part([ell(20,19,12,10)],G,bias=.18)
    a.part([ell(15,27,11,6)],G[1:],bias=.22)
    a.part([ell(15,31.6,7.4,2.6)],CR[1:],rim=False)
    EYES(a)
    a.part([ell(21,10,2.6,2.8)],RD[1:],bias=.3); a.px(20,9,'#ffffff')
    a.px(8,25,OUT); a.px(9,25,OUT); a.px(15,25,OUT); a.px(16,25,OUT)
    a.line((7,29),(22,29),OUT)
    for x in (9,18): a.px(x,30,'#ffffff'); a.px(x,31,'#ffffff')
    a.part(bez([(8,27),(0,28),(0,40),(6,39)],1.3,.6),CR[2:]); a.part(bez([(23,29),(32,31),(28,42),(35,40)],1.3,.6),CR[2:])
    # mong om ngoc
    pearl(a,11,43)
    a.part(bez([(28,34),(22,36),(16,40),(15,42)],3,2),G[1:],bias=.14)
    for d in (-2,1,4): a.line((15,42),(13+d,46),CR[3])
    cloud(a,52,56,6); cloud(a,11,57,5)
    for x,y in [(42,3),(59,36),(3,14),(30,49)]:
        a.px(x,y,'#ffffff')
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)): a.px(x+dx,y+dy,G[4])
    return a

K='#180c24'
def rows(a,x,y,r,m,flip=False):
    for j,row in enumerate(m):
        row=row[::-1] if flip else row
        for i,ch in enumerate(row):
            if ch in r: a.px(x+i,y+j,r[ch])
C={'k':K,'w':'#ffffff','g':'#ffcc34','o':'#d8481c','b':'#8ac8ff','t':'#0f6a74','d':'#8a4a08','y':'#fff08c'}
def A(a):   # tron, hai mat bang nhau
    m=['..kkkk..','.kwwwwk.','kwwkkkwk','kwkwwkkk','kwkwkkkk','kwkkkbkk','.kwkkkk.','..kkkk..']
    for x in (10,22): rows(a,x,15,C,m)
def B(a):   # uy nghi: may xech, trong vang
    m=['tt.......','.ttttt...','..kkkttt.','.kwwgkkk.','kwwgkkggk','.kwgkkgk.','..kkkkk..']
    rows(a,9,14,C,m); rows(a,22,14,C,m,True)
def Cc(a):  # cuoi hien: mat nham cong
    m=['..ttttt..','.t.....t.','.........','..kkkkk..','.kk...kk.','kk.....kk']
    for x in (9,22): rows(a,x,15,C,m)
from PIL import Image,ImageDraw,ImageFont
# mat tron long lanh nhu cac cap truoc
def R(a): eye(a,12,18,4); eye(a,24,18,3)
EYES=R; form5().save('W5r')
S='/home/claude/sixfold-td/game/src/sprites/'
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
W=Image.new('RGB',(600,800),(34,27,20)); d=ImageDraw.Draw(W)
for i,(n,p) in enumerate([('Dạng 1',S+'W1.png'),('Dạng 2',S+'W2.png'),('Dạng 3',S+'W3.png'),('Pure vàng','W5r.png')]):
    x=(i%2)*300; y=(i//2)*400; im=Image.open(p).convert('RGBA')
    d.text((x+150,y+20),n,font=f,fill=(255,211,90),anchor='mm')
    d.rectangle((x+4,y+40,x+296,y+312),fill=(36,58,43)); b=im.resize((im.width*4,im.height*4),0); W.paste(b,(x+150-b.width//2,y+308-b.height),b)
    d.rectangle((x+4,y+318,x+296,y+396),fill=(36,58,43)); W.paste(im,(x+150-im.width//2,y+325),im)
W.save('/home/claude/out/Bo ca chep.png')
