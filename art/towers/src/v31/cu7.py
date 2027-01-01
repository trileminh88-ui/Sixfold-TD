exec(open('pure5.py').read().split('\nP=[')[0])
import math
PU=['#1c0c38','#361a66','#58309c','#8454d0','#be90f8']
def cu5():
    a=Art(); base(a)
    # may cuon thoi Ly: hai ben va sau dau
    def may(cx,cy,r,d,tx,ty):
        a.part(bez([(cx,cy+r*.7),((cx+tx)/2,cy+r+3),(tx,(cy+ty)/2),(tx,ty)],r*.55,.4),G[1:],bias=.08)
        a.part([ell(cx,cy,r,r)],G[1:],bias=.1)
        for i in range(28):
            t=i*.34; q=(r-1)*(1-i/32)
            a.px(round(cx+d*q*math.cos(t)),round(cy+q*math.sin(t)),G[0])
    # trang ram tron, van may cuon chim trong trang
    a.part([ell(32,23,22,22)],['#c87c10','#f4b424','#ffe474','#fff2b4'],bias=.12)
    for cx,cy,r,d in [(19,12,5,1),(45,12,5,-1),(13,26,3.6,-1),(51,26,3.6,1),(32,6,3.6,1)]:
        for i in range(34):
            t=i*.3; q=r*(1-i/38)
            a.px(round(cx+d*q*math.cos(t)),round(cy+q*math.sin(t)),'#e09a18')
        for k in range(1,6): a.px(cx-d*k+d*r,cy+1+k//3,'#e09a18')
    for yy in range(0,30):
        for xx in range(8,56):
            if (xx-32)**2+(yy-14)**2<=225 and (xx-32)**2+(yy-8)**2>196: a.g[(xx,yy)]=GD[3] if yy<24 else GD[2]
    for s in (-1,1):
        for i,(x,y) in enumerate([(31,16),(30,26),(27,36),(22,44)]):
            a.part(bez([(32+s*10,36),(32+s*20,30),(32+s*x,y+8),(32+s*x,y)],6-i*.4,1),PU,bias=.12-i*.04)
            a.px(32+s*x,y+1,GD[4]); a.px(32+s*x,y+2,GD[3])
    a.part([ell(32,37,14,17)],PU,bias=.08); a.part([ell(32,45,9,10)],CR[1:],rim=False,bias=.05)
    for y in (42,46,50):
        for x in (27,32,37): a.px(x,y,PU[3]); a.px(x-1,y-1,PU[3]); a.px(x+1,y-1,PU[3])
    for s in (-1,1): a.part(bez([(32+s*5,26),(32+s*10,20),(32+s*13,16),(32+s*18,10)],4,.8),PU,bias=.1)
    a.part([ell(26,31,7.4,7.4)],CR[1:]); a.part([ell(38,31,7.4,7.4)],CR[1:])
    for x in (26,38): a.part([ell(x,31,5.6,5.6)],GD[2:],flat=1); eye(a,x,31,4)
    a.poly([(29,36),(35,36),(32,42)],GD[3]); a.line((32,37),(32,41),GD[1])
    seal(a,32,22)
    for x in (25,39): a.part([cap(x,53,x,55,2.6)],GD[1:])
    a.part(bez([(21,39),(26,45),(38,45),(43,39)],1.8,1.8),G[1:],bias=.14); a.part([ell(32,45,3.2,3.2)],RD[1:],bias=.25); a.px(31,44,'#ffffff')
    cloud(a,9,57,5); cloud(a,55,57,5); spark(a,[(3,24),(61,24),(44,3),(20,14)]); return a
cu5().save('D5g')
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
W=Image.new('RGB',(900,440),(34,27,20)); d=ImageDraw.Draw(W)
S='/home/claude/sixfold-td/game/src/sprites/'
for i,(n,p) in enumerate([('Dạng 3',S+'D3.png'),('Pure cũ','D5.png'),('Pure mới','D5g.png')]):
    x=i*300; im=Image.open(p).convert('RGBA'); d.text((x+150,20),n,font=f,fill=(255,211,90),anchor='mm')
    d.rectangle((x+4,40,x+296,340),fill=(36,58,43)); b=im.resize((im.width*4,im.height*4),0); W.paste(b,(x+150-b.width//2,336-b.height),b)
    d.rectangle((x+4,350,x+296,436),fill=(36,58,43)); W.paste(im,(x+150-im.width//2,360),im)
W.save('/home/claude/out/Cu pure.png')
