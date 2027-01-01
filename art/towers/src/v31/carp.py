import sys,math; sys.path.insert(0,'../v4'); import lib
from lib import Art,cap,ell,bez
lib.N=64; OUT=lib.OUT
from PIL import Image,ImageDraw
BL=['#0c2458','#14468e','#2074c4','#42a8e8','#a4e4ff']
TE=['#08343c','#0e6268','#17968e','#3cc8ae','#a8f4d8']
RD=['#5a1210','#9a2414','#d8481c','#f87c28','#ffc060']
GD=['#6a3408','#a8600c','#e09a18','#ffcc34','#fff08c']
CR=['#8a7a8a','#c8bcc8','#ece4ec','#fffaf0','#ffffff']
ST=['#2f2b3c','#4a475c','#6d6a7e','#95919f','#c4c0c4']
def base(a):
    a.part([ell(32,57,21,6)],ST[:4],bias=-.1); a.part([ell(32,54,21,6)],ST[1:])
    a.part([ell(32,52.5,17,4.4)],BL[1:4],rim=False)
    for x in (18,32,46): a.px(x,59,BL[3]); a.px(x,60,BL[2])
def splash(a,y=52,n=1):
    for x,r in [(16,5),(48,5),(23,3.4),(41,3.4)]: a.part([ell(x,y,r,r*.62)],BL[2:])
    for x,yy in [(9,y-7),(55,y-9),(13,y-13),(52,y-3)][:2+n]:
        a.px(x,yy,BL[4]); a.px(x,yy+1,BL[3]); a.px(x,yy+2,BL[2])
def eye(a,x,y,r=3):
    a.part([ell(x,y,r+1,r+1.2)],['#ffffff']*2,rim=False,flat=0)
    for yy in range(y-r,y+r+1):
        for xx in range(x-r,x+r+1):
            if (xx-x)**2+(yy-y)**2<=r*r-1: a.px(xx,yy,'#180c24')
    a.px(x-1,y-1,'#ffffff'); a.px(x-2+1,y-2+1,'#ffffff'); a.px(x+1,y+1,'#8ac8ff')
def scales(a,H,col,step=5):
    for (x,y) in H:
        row=y//3; off=(row%2)*(step//2)
        if y%3==0 and (x+off)%step in (1,2): a.px(x,y,col)
        if y%3==1 and (x+off)%step==0: a.px(x,y,col)
def form1():
    a=Art(); base(a)
    a.part(bez([(40,40),(48,38),(52,30),(54,26)],5,1),RD[1:]); a.part(bez([(40,42),(50,44),(54,46),(56,50)],4,1),RD[1:])
    H=a.part([ell(31,40,13,12)],RD,bias=.06); 
    a.part([ell(29,45,9,6)],CR[1:],rim=False,bias=.1)
    scales(a,{p:1 for p in H if p[0]>33 and p[1]<45},RD[1])
    a.part(bez([(30,30),(34,22),(40,23),(40,31)],3,1.5),BL[1:])
    a.part([ell(35,48,6,2.6,.7)],BL[2:])
    eye(a,24,37,4); eye(a,36,37,3)
    a.part([ell(17,43,2.6,2.2)],RD[2:]); a.px(17,43,OUT)
    a.px(21,43,'#ff9aa8'); a.px(22,43,'#ff9aa8'); a.px(40,42,'#ff9aa8')
    splash(a,53,0); return a
def form2():
    a=Art(); base(a)
    # thac vu mon
    a.part([cap(46,10,48,50,5,7)],BL[1:],bias=.05)
    for x,y in [(45,16),(49,24),(46,34),(50,42)]: a.line((x,y),(x,y+5),BL[4])
    a.part(bez([(34,42),(44,40),(50,34),(52,22)],8,3),RD,bias=.05)
    a.part(bez([(52,22),(46,14),(44,8),(46,3)],4,1),GD[1:]); a.part(bez([(52,22),(58,18),(61,12),(59,6)],4,1),GD[1:])
    H=a.part(bez([(22,30),(26,46),(38,48),(48,34)],11,6),RD,bias=.08)
    scales(a,{p:1 for p in H if p[0]>28},GD[3])
    a.part(bez([(26,22),(34,16),(42,20),(44,30)],3.4,1.2),GD[1:])
    a.part(bez([(30,46),(30,52),(38,52),(42,48)],3.4,1),GD[1:])
    a.part([ell(21,29,11,10.4)],RD,bias=.14); a.part([ell(19,34,7,4)],CR[1:],rim=False,bias=.1)
    eye(a,18,27,4); eye(a,28,26,3)
    a.part([ell(10,33,3,2.6)],GD[2:]); a.px(10,33,OUT)
    a.part(bez([(11,34),(5,36),(4,42),(7,45)],1.4,.6),GD[2:]); a.part(bez([(14,36),(12,42),(15,45),(18,44)],1.2,.6),GD[2:])
    a.part([ell(25,21,3,2)],GD[2:]); splash(a,52,2); return a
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
    eye(a,17,23,4); eye(a,28,23,3)
    a.line((13,17),(21,18),GD[3]); a.line((25,18),(31,17),GD[3])
    a.px(9,30,OUT); a.px(13,30,OUT); a.line((9,34),(20,35),OUT); a.px(11,35,'#ffffff'); a.px(17,36,'#ffffff')
    a.part(bez([(8,31),(1,30),(1,40),(6,43)],1.3,.6),GD[2:]); a.part(bez([(22,32),(28,36),(24,43),(29,45)],1.3,.6),GD[2:])
    # ngoc
    a.part([ell(8,49,4.6,4.6)],RD[1:],bias=.2); a.px(6,47,"#ffffff"); a.px(7,47,"#ffffff")
    splash(a,57,0); return a
form3().save('c3')
W=Image.new('RGB',(780,400),(34,27,20)); d=ImageDraw.Draw(W)
F=ImageDraw.ImageFont if False else None
from PIL import ImageFont
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
for i,n in enumerate(['1. Cá chép con','2. Vượt vũ môn','3. Hoá rồng']):
    d.rectangle((i*260+3,40,i*260+257,296),fill=(63,107,52))
    im=Image.open(f'c{i+1}.png').convert('RGBA'); print(im.size,im.getbbox())
    b=im.resize((im.width*4,im.height*4),0); W.paste(b,(i*260+130-b.width//2,40+256-b.height),b)
    d.text((i*260+130,20),n,font=f,fill=(255,211,90),anchor='mm')
    s=im.resize((round(im.width*.94),round(im.height*.94)),Image.LANCZOS)
    d.rectangle((i*260+3,326,i*260+257,398),fill=(63,107,52)); W.paste(s,(i*260+130-s.width//2,332),s)
d.text((10,311),'Cỡ gần thật:',font=f,fill=(243,232,210),anchor='lm')
W.save('ca chep hoa rong.png')
