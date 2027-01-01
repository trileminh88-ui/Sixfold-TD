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
def eye_s(a,x,y):   # long trang nhu cu, trong den nho hon
    a.part([ell(x,y,5,5.2)],['#ffffff']*2,rim=False,flat=0)
    for yy in range(y-3,y+4):
        for xx in range(x-3,x+4):
            if (xx-x)**2+(yy-y)**2<=10: a.px(xx,yy,'#180c24')
    a.px(x-1,y-1,'#ffffff'); a.px(x-2,y-1,'#ffffff'); a.px(x-1,y-2,'#ffffff'); a.px(x+1,y+1,'#8ac8ff')
def R(a): eye_s(a,12,18); eye_s(a,24,18)
EYES=R; form5().save('W5r')
from helpers import base
def form3():
    a=Art(); base(a)
    # cuon song
    for s in (1,): a.part(bez([(32+s*8,52),(32+s*20,50),(32+s*24,42),(32+s*18,40)],5,1.6),BL[1:],bias=.08)
    body=[((30,50),(52,52),(56,36),(42,34),6,6.4),((42,34),(28,32),(30,20),(44,18),6.4,6.4),((44,18),(54,16),(58,24),(54,30),4.6,2)]
    # duoi truoc, than sau
    t=bez([(44,16),(56,8),(62,18),(56,28)],4,1.4); a.part(t,TE)
    a.part(bez([(56,28),(52,34),(56,40),(62,38)],2,.6),GD[1:])
    H=a.part(bez([(28,50),(54,56),(60,32),(40,32)],6.4,6),TE,bias=.06)
    H.update(a.part(bez([(40,32),(26,32),(34,14),(48,18)],6,5),TE,bias=.06))
    a.part(bez([(28,52),(40,55),(50,52),(53,44)],2.6,2),CR[1:],bias=.1)
    # vay lung lua
    for x,y,dx,dy in [(52,34,7,-2),(48,14,3,-6)]:
        a.part(bez([(x,y),(x+dx*.5,y+dy*.5),(x+dx,y+dy*.6),(x+dx,y+dy)],3,.6),RD[1:])
    # chan
    for x,y in [(44,50),(30,33)]:
        a.part([cap(x,y,x-2,y+5,2.6,2)],TE[1:]); 
        for d in (-3,0,3): a.line((x-2,y+6),(x-2+d,y+8),GD[3])
    # bom va sung
    for p in [[(24,22),(34,14),(36,26),(42,28)],[(22,30),(32,30),(32,40),(40,42)]]: a.part(bez(p,4,.8),RD[1:],bias=.08)
    a.part(bez([(19,18),(16,8),(20,5),(22,3)],2.4,1),GD[1:]); a.part(bez([(25,19),(30,10),(28,6),(30,2)],2.4,1),GD[1:]); a.part([cap(17,10,12,6,1.2)],GD[2:]); a.part([cap(29,9,35,5,1.2)],GD[2:])
    a.part([ell(21,26,11,10)],TE,bias=.14); a.part([ell(15,32,9,5.4)],TE[1:],bias=.16)
    a.part([ell(16,36,7,2.4)],CR[1:],rim=False)
    eye_s(a,16,23); eye_s(a,28,23)
    a.line((13,17),(21,18),GD[3]); a.line((25,18),(31,17),GD[3])
    a.px(9,30,OUT); a.px(13,30,OUT); a.line((9,34),(20,35),OUT); a.px(11,35,'#ffffff'); a.px(17,36,'#ffffff')
    a.part(bez([(8,31),(1,30),(1,40),(6,43)],1.3,.6),GD[2:]); a.part(bez([(22,32),(28,36),(24,43),(29,45)],1.3,.6),GD[2:])
    # ngoc
    a.part([ell(8,49,4.6,4.6)],RD[1:],bias=.2); a.px(6,47,"#ffffff"); a.px(7,47,"#ffffff")
    splash(a,57,0); return a
form3().save('W3e')
S='/home/claude/sixfold-td/game/src/sprites/'
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
W=Image.new('RGB',(600,800),(34,27,20)); d=ImageDraw.Draw(W)
for i,(n,p) in enumerate([('Dạng 1',S+'W1.png'),('Dạng 2',S+'W2.png'),('Dạng 3','W3e.png'),('Pure vàng','W5r.png')]):
    x=(i%2)*300; y=(i//2)*400; im=Image.open(p).convert('RGBA')
    d.text((x+150,y+20),n,font=f,fill=(255,211,90),anchor='mm')
    d.rectangle((x+4,y+40,x+296,y+312),fill=(36,58,43)); b=im.resize((im.width*4,im.height*4),0); W.paste(b,(x+150-b.width//2,y+308-b.height),b)
    d.rectangle((x+4,y+318,x+296,y+396),fill=(36,58,43)); W.paste(im,(x+150-im.width//2,y+325),im)
W.save('/home/claude/out/Bo ca chep.png')
