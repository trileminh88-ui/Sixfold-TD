exec(open('pure5.py').read().split('\nP=[')[0])
import math
s=open('all.py').read()
exec(s[s.index('PU=['):s.index('def voi1')].replace('def eyes','def eyes_old').replace('def spark','def spark_old'))
def round_eyes(a,x1,x2,y,r): eye(a,x1,y,r); eye(a,x2,y,r)
def leaf(a,x,y,ang,r=4):
    a.part([ell(x,y,r,r*.55,ang)],MS[1:],bias=.15); a.line((round(x-math.cos(ang)*r*.6),round(y-math.sin(ang)*r*.6)),(round(x+math.cos(ang)*r*.6),round(y+math.sin(ang)*r*.6)),MS[4])
def nghe5():
    a=Art(); base(a)
    # dao lua vang: moi cum la moc them mot ngon lua
    def flame(x0,y0,x1,y1,x2,y2,r):
        a.part(bez([(x0,y0),(x1,y1),(x1,y2),(x2,y2)],r,.5),G[1:],bias=.12)
    for x0,y0,x1,y1,x2,y2,_ in [(12,26,0,30,3,14,4),(13,40,0,46,1,32,3.6),(13,16,1,16,6,3,4),(23,9,14,4,20,0,3.4),
                              (35,8,44,4,39,0,3.4),(46,14,60,12,54,2,4),(50,25,63,26,61,12,4),(48,37,63,44,62,30,3.6)]:
        flame(x0,y0,x1,y1,x2,y2,_)
    a.part(bez([(46,48),(66,48),(62,22),(50,24)],5,3),MS[1:]); 
    for x,y,t in [(58,20,-.6),(61,32,1.2),(50,20,.2),(60,42,1.6)]: leaf(a,x,y,t,5)
    a.part([ell(37,40,15,12)],NG,bias=.08)
    for x in (45,52): a.part([cap(x-3,42,x,53,5,4)],NG)
    for x in (21,36):
        a.part([cap(x,40,x,52,5.2,5.6)],NG,bias=.12); a.part([cap(x-4,49,x+4,49,1.8)],GD[1:]); a.part([ell(x,49,1.6,1.6)],RD[2:])
        for d in (-2,0,2): a.px(x+d,56,OUT)
    for cx,cy,rr,d in [(47,43,4,1),(52,46,2.6,-1)]:
        for i in range(24):
            t=i*.32; q=rr*(1-i/30); a.px(round(cx+d*q*math.cos(t)),round(cy+q*math.sin(t)),NG[1])
    for x,y,r in [(10,28,7),(12,16,7),(21,8,7),(34,7,7),(45,13,7),(49,25,7),(47,37,6),(11,39,6),(19,45,5),(40,45,5)]:
        a.part([ell(x,y,r,r)],MS[1:],bias=.02)
        a.px(int(x)-2,int(y)-3,MS[4]); a.px(int(x)-1,int(y)-3,MS[4])
    a.part([ell(29,27,15,14)],NG,bias=.14); a.part([ell(27,36,11,6.4)],CR[1:],rim=False)
    for s,x in ((-1,19),(1,39)): a.part(bez([(x,15),(x+s*2,6),(x+s*8,10),(x+s*9,1)],2.8,.7),GD[1:],bias=.1)
    round_eyes(a,22,36,25,4); a.line((17,19),(26,21),BR[1]); a.line((32,21),(41,19),BR[1])
    a.part([ell(28,32,4,2.8)],BR[1:]); a.poly([(20,37),(36,37),(28,43)],'#7a1a24')
    for x in (22,33): a.poly([(x,37),(x+2,37),(x+1,40)],'#ffffff')
    a.part([ell(28,16,2.6,3)],RD[2:],bias=.2); a.px(27,15,'#ffffff')
    a.part(bez([(18,40),(22,48),(36,48),(40,40)],1.8,1.8),GD[1:]); a.part([ell(29,47,2.6,2.6)],RD[2:])
    cloud(a,8,57,5); cloud(a,52,57,6); spark(a,[(3,51),(60,52),(9,4),(54,22)])
    return a
nghe5().save('N5g')
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
W=Image.new('RGB',(900,440),(34,27,20)); d=ImageDraw.Draw(W)
S='/home/claude/sixfold-td/game/src/sprites/'
for i,(n,p) in enumerate([('Dạng 3',S+'N3.png'),('Pure lúc nãy','N5da1.png'),('Pure nối từ 3','N5g.png')]):
    x=i*300; im=Image.open(p).convert('RGBA'); d.text((x+150,20),n,font=f,fill=(255,211,90),anchor='mm')
    d.rectangle((x+4,40,x+296,340),fill=(36,58,43)); b=im.resize((im.width*4,im.height*4),0); W.paste(b,(x+150-b.width//2,336-b.height),b)
    d.rectangle((x+4,350,x+296,436),fill=(36,58,43)); W.paste(im,(x+150-im.width//2,360),im)
W.save('/home/claude/out/Nghe pure.png')
