exec(open('pure5.py').read().split('\nP=[')[0])
def gold(a): base(a)
def long5():
    a=Art(); gold(a)
    # khuc uon deu kieu rong thoi Ly, vuon sau lung
    y=lambda *p: a.part(bez(list(p[:4]),p[4],p[5]),TE[:4],bias=-.02)
    y((44,18),(48,0),(62,2),(60,14),4.4,3.6); y((60,14),(58,26),(68,26),(62,34),3.6,2.4)
    y((30,22),(34,2),(12,-2),(6,12),4.2,2.8); y((6,12),(0,24),(10,26),(3,38),2.8,1)
    for x,yy,dx,dy in [(52,5,3,-4),(63,22,4,-1),(20,3,-1,-4),(4,18,-4,-1),(5,31,-4,1)]:
        a.part(bez([(x,yy+2),(x+dx*.4,yy+dy*.4),(x+dx*.9,yy+dy*.6),(x+dx,yy+dy)],2.4,.4),G[1:],bias=.14)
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
    a.part(bez([(22,18),(18,11),(25,9),(23,2)],3.4,.4),G[1:],bias=.14); a.part(bez([(22,18),(27,13),(25,9),(29,6)],2,.4),G[1:],bias=.14)
    a.part([ell(22,18,2.4,2.6)],RD[1:],bias=.3); a.px(21,17,'#ffffff')
    # ngoc
    a.part([ell(8,49,4.6,4.6)],RD[1:],bias=.2); a.px(6,47,"#ffffff"); a.px(7,47,"#ffffff")
    cloud(a,19,57,5); cloud(a,52,57,6); spark(a,[(60,46),(13,8),(40,5),(3,56)]); return a
long5().save('W5ly')
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
W=Image.new('RGB',(900,440),(34,27,20)); d=ImageDraw.Draw(W)
S='/home/claude/sixfold-td/game/src/sprites/'
for i,(n,p) in enumerate([('Dạng 3',S+'W3.png'),('Pure vàng cũ','W5.png'),('Pure nối từ 3','W5ly.png')]):
    x=i*300; im=Image.open(p).convert('RGBA'); d.text((x+150,20),n,font=f,fill=(255,211,90),anchor='mm')
    d.rectangle((x+4,40,x+296,340),fill=(36,58,43)); b=im.resize((im.width*4,im.height*4),0); W.paste(b,(x+150-b.width//2,336-b.height),b)
    d.rectangle((x+4,350,x+296,436),fill=(36,58,43)); W.paste(im,(x+150-im.width//2,360),im)
W.save('/home/claude/out/Long Than pure.png')
