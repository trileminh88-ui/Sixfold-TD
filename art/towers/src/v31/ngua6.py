exec(open('pure5.py').read().split('\nP=[')[0])
def eye_h(a,x,y):
    a.part([ell(x,y,4,4.2)],['#ffffff']*2,rim=False,flat=0)
    for yy in range(y-2,y+3):
        for xx in range(x-2,x+3):
            if (xx-x)**2+(yy-y)**2<=5: a.px(xx,yy,'#180c24')
    a.px(x-1,y-1,'#ffffff'); a.px(x+1,y+1,'#8ac8ff')
s=open('all.py').read()
HS=['#3a0a10','#6e140f','#a62414','#cc3a1a','#ec6a2c']
def ngua5():
    a=Art(); base(a)
    # dao lua vang kieu chu thich dinh lang
    for x0,y0,x1,y1,x2,y2,r in [(24,26,6,28,4,12,4),(22,38,4,44,1,30,3.6),(30,14,14,6,10,1,3),(36,16,40,2,52,0,3.8),
                                (44,26,54,6,63,12,3.8),(48,36,66,32,62,20,3.6),(50,46,66,48,62,34,3.2)]:
        a.part(bez([(x0,y0),(x1,y1),(x1,y2),(x2,y2)],r,.5),G[1:],bias=.12)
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
    # yen sat, nem do vien vang
    a.part(bez([(33,33),(38,29),(46,30),(50,35)],3,2.6),RD[1:],bias=.1)
    a.poly([(34,34),(49,34),(47,45),(37,45)],'#9a2414')
    for x in range(35,49): a.px(x,45,'#ffcc34'); a.px(x,44,'#e09a18')
    a.part([ell(42,39,3.6,3.6)],ST[1:],bias=.2); a.part([ell(42,39,1.4,1.4)],G[2:],rim=False)
    for x in (37,40,43,46): a.px(x,47,'#ffcc34'); a.px(x,48,'#e09a18')
    # day cuong sat
    a.line((7,23),(19,27),ST[3]); a.line((7,22),(19,26),ST[1]); a.line((19,26),(28,14),ST[3]); a.line((19,27),(34,36),'#ffcc34')
    a.part([ell(19,27,2,2)],G[2:],bias=.2)
    eye_h(a,14,18); eye_h(a,25,18); a.px(9,26,OUT); a.px(13,27,OUT); a.line((10,29),(17,29),OUT)
    a.part(bez([(28,40),(32,46),(44,47),(50,40)],2,2),GD[1:])
    cloud(a,9,57,5); cloud(a,54,57,5.4); spark(a,[(3,50),(60,54),(5,5),(27,2)]); return a

def ped(a,col,r=21):
    a.part([ell(32,58,r,5.4)],ST[:4],bias=-.1); a.part([ell(32,55.5,r,5.4)],ST[1:])
    import math
    for x in range(32-r+3,32+r-2):
        y=round(55.5+5.4*math.sqrt(max(0,1-((x+.5-32)/r)**2)))+1
        a.px(x,y,col)
def spark_o(a,pts,c='#fff08c'):
    for x,y in pts:
        a.px(x,y,'#ffffff')
        for d in ((1,0),(-1,0),(0,1),(0,-1)): a.px(x+d[0],y+d[1],c)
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
    eye_h(a,14,18); eye_h(a,25,18); a.px(9,26,OUT); a.px(13,27,OUT); a.line((10,29),(17,29),OUT)
    a.part(bez([(28,40),(32,46),(44,47),(50,40)],2,2),GD[1:])
    spark_o(a,[(4,40),(8,8),(58,40)]); return a
ngua3().save('F3e')
ngua5().save('F5g')
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
W=Image.new('RGB',(900,440),(34,27,20)); d=ImageDraw.Draw(W)
S='/home/claude/sixfold-td/game/src/sprites/'
for i,(n,p) in enumerate([('Dạng 3 lúc nãy',S+'F3.png'),('Dạng 3 mới','F3e.png'),('Pure','F5g.png')]):
    x=i*300; im=Image.open(p).convert('RGBA'); d.text((x+150,20),n,font=f,fill=(255,211,90),anchor='mm')
    d.rectangle((x+4,40,x+296,340),fill=(36,58,43)); b=im.resize((im.width*4,im.height*4),0); W.paste(b,(x+150-b.width//2,336-b.height),b)
    d.rectangle((x+4,350,x+296,436),fill=(36,58,43)); W.paste(im,(x+150-im.width//2,360),im)
W.save('/home/claude/out/Ngua pure.png')
