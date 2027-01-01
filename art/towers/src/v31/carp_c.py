exec(open('pure5.py').read().split('\nP=[')[0])
from helpers import base
def geye(a,x,y,r):
    eye(a,x,y,r)
    for yy in range(y-r,y+r+1):
        for xx in range(x-r,x+r+1):
            q=(xx-x)**2+(yy-y)**2
            if (r-2)**2<q<=r*r-1 and yy>=y: a.px(xx,yy,'#ffcc34')
    for yy in range(y-r-2,y-r+2):
        for xx in range(x-r-1,x+r+2):
            if (xx,yy) in a.g and yy<=y-r+1: a.g[(xx,yy)]='#0e6268'
def n1():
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
def n2():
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
    eye(a,18,27,4); eye(a,28,26,3); a.line((14,21),(21,22),RD[0]); a.line((26,22),(31,20),RD[0])
    a.part([ell(10,33,3,2.6)],GD[2:]); a.px(10,33,OUT)
    a.part(bez([(11,34),(5,36),(4,42),(7,45)],1.4,.6),GD[2:]); a.part(bez([(14,36),(12,42),(15,45),(18,44)],1.2,.6),GD[2:])
    a.part([ell(25,21,3,2)],GD[2:]); splash(a,52,2); return a
def n3():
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
    geye(a,17,23,4); geye(a,28,23,3)
    a.line((12,17),(21,19),GD[3]); a.line((25,19),(32,17),GD[3])
    a.px(9,30,OUT); a.px(13,30,OUT); a.line((9,34),(20,35),OUT); a.px(11,35,'#ffffff'); a.px(17,36,'#ffffff')
    a.part(bez([(8,31),(1,30),(1,40),(6,43)],1.3,.6),GD[2:]); a.part(bez([(22,32),(28,36),(24,43),(29,45)],1.3,.6),GD[2:])
    # ngoc
    a.part([ell(8,49,4.6,4.6)],RD[1:],bias=.2); a.px(6,47,"#ffffff"); a.px(7,47,"#ffffff")
    splash(a,57,0); return a

f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
W=Image.new('RGB',(900,560),(34,27,20)); d=ImageDraw.Draw(W)
S='/home/claude/sixfold-td/game/src/sprites/'
for i,fn in enumerate((n1,n2,n3)): fn().save('W%dn'%(i+1))
for r,(lab,ps) in enumerate([('Gốc (đã duyệt)',[S+'W1.png',S+'W2.png',S+'W3.png']),('Đề xuất',['W1n.png','W2n.png','W3n.png'])]):
    y=r*280; d.text((10,y+16),lab,font=f,fill=(255,211,90),anchor='lm')
    for i,p in enumerate(ps):
        x=i*300; im=Image.open(p).convert('RGBA')
        d.rectangle((x+4,y+34,x+296,y+276),fill=(36,58,43)); b=im.resize((im.width*4,im.height*4),0); b=b.crop((0,b.height-240,b.width,b.height)); W.paste(b,(x+150-b.width//2,y+34),b)
W.save('/home/claude/out/Bo ca chep.png')
