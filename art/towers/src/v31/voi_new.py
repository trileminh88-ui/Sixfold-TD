exec(open('pure5.py').read().split('\nP=[')[0])
src=open('all.py').read()
exec(src[src.index('PU=['):src.index('def voi1')].replace('def eyes','def eyes_old'))
IV=['#6a4818','#b8904c','#f0d898','#fff4cc','#fffef4']
def tusk(a,pts,r):
    a.part(bez(pts,r+.45,.9),['#7a4a10']*2,rim=False); a.part(bez(pts,r,.5),['#d89428','#f0bc48','#ffe088','#fff4c8'],rim=False,bias=.18)
def round_eyes(a,x1,x2,y,r): eye(a,x1,y,r); eye(a,x2,y,r)
import math

BZ=['#3a2008','#6a4014','#9a6a24','#c89a40','#f0d080']
DR=['#241404','#4a2c0c','#6a4416','#8a5e20','#ac7c30']
PA=['#0e3430','#1c5a4c','#34846c','#64ac88','#b0dcb4']
FE=['#4a2410','#8a4a1c','#c07a34']
def feathers(a,y,specs):
    for s,tx,ty,mx,my in specs:
        X=lambda x:32+s*x
        p=[(X(mx*.25),y),(X(mx*.5),y-6),(X(mx),my),(X(tx),ty)]
        a.part(bez(p,2.9,.7),['#3a1808','#8a4a1c','#c07a34','#e8ac58'],bias=.14)
        q=[(X(mx*.25),y-2),(X(mx*.5),y-7),(X(mx),my),(X(tx),ty)]
        a.part(bez(q,.9,.6),['#fff4dc']*2,rim=False)
        a.part([ell(X(tx),ty,1.5,1.5)],['#1c5a4c','#34846c','#64ac88'],rim=False,bias=.2)
def band(a,y,w):
    a.part([cap(32-w,y,32+w,y,2.6)],BZ[1:],bias=.14)
    for x in range(32-w,32+w+1,4): a.px(x,y-1,PA[3]); a.px(x+1,y,PA[3]); a.px(x+2,y+1,PA[3])
def drum(a,cx,cy,r,points=12):
    a.part([ell(cx,cy,r,r)],DR[1:] if r>20 else BZ[1:],bias=.08)
    for y in range(int(cy-r),int(cy+r)+1):
        for x in range(int(cx-r),int(cx+r)+1):
            if (x,y) not in a.g: continue
            d=math.hypot(x+.5-cx,y+.5-cy)/r; t=math.atan2(y+.5-cy,x+.5-cx)
            star=.18+.36*max(0,math.cos(t*points))**3
            if d<star: a.px(x,y,BZ[4] if d<star*.7 else '#ffe8a0')
            elif .66<d<.76: a.px(x,y,PA[2])
            elif .84<d<.93: a.px(x,y,BZ[0] if int((t+math.pi)*r/2.2)%2 else BZ[4])
def cloth(a,y0,y1,half):
    a.poly([(32-half,y0),(32+half,y0),(32+half-2,y1),(32-half+2,y1)],PA[1])
    for x in range(32-half+1,32+half):
        z=abs((x%6)-3)
        a.px(x,y0+1,BZ[3]); a.px(x,y1-3+z//2,BZ[4]); a.px(x,y1,BZ[2])
def birds(a,cx,cy,r,angles):
    for g in angles:
        t=math.radians(g); x,y=round(cx+r*math.cos(t)),round(cy+r*math.sin(t))
        for dx,dy in [(-2,0),(-1,-1),(0,0),(1,-1),(2,-2),(0,1),(-3,0)]: a.px(x+dx,y+dy,'#fff4dc')
def legs(a,y0,xs,w):
    for x in xs:
        a.part([cap(x,y0,x,53,w,w+.4)],EL[1:]); a.part([cap(x-w+1,51,x+w-1,51,1.6)],BZ[1:],bias=.1); a.px(x,51,PA[3])
        for d in (-2,0,2): a.px(x+d,55,CR[3])
def ears(a,dx,y,rx,ry):
    for s in (-1,1):
        a.part([ell(32+s*dx,y,rx,ry,s*.3)],EL[1:]); a.part([ell(32+s*(dx+1),y+1,rx-3.4,ry-3.6,s*.3)],PK[2:],rim=False)

def voi2():
    a=Art(); ped(a,GD[3],21)
    legs(a,45,(24,40),4.6)
    a.part([ell(32,43,12,9.4)],EL[1:])
    cloth(a,39,49,11)
    ears(a,16,28,10,12)
    a.part([ell(32,28,12.6,12)],EL[1:],bias=.1)
    for s in (-1,1):
        tusk(a,[(32+s*7,34),(32+s*12,39),(32+s*19,38),(32+s*21,31)],1.8)
        tusk(a,[(32+s*5,37),(32+s*8,47),(32+s*16,47),(32+s*18,40)],2.4)
    a.part(bez([(32,33),(32,42),(33,49),(40,46)],4,2.2),EL[1:],bias=.12)
    for y in (39,43): a.line((30,y),(34,y),EL[2])
    feathers(a,19,[(1,0,3,1,10),(1,13,5,6,8),(-1,13,5,6,8)])
    band(a,19,9); drum(a,32,18,4.6,8)
    round_eyes(a,26,38,28,3); cheek(a,20,33); cheek(a,43,33)
    return a

def voi3():
    a=Art(); ped(a,GD[3],25)
    a.part([ell(32,39,19,11)],PA[1:],bias=.02); a.part([cap(15,44,49,44,1.6)],BZ[1:])
    legs(a,45,(22,42),5.4)
    a.part([ell(32,43,12,10)],EL[1:])
    cloth(a,38,50,14)
    ears(a,18,27,11.6,14)
    a.part([ell(32,26,13.6,13)],EL[1:],bias=.1)
    # voi gio cao sang trai
    a.part(bez([(32,33),(32,54),(4,54),(7,26)],5.8,3.4),[EL[0]]*2,rim=False)
    a.part(bez([(7,26),(8,20),(13,20),(13,24)],3.4,2.8),[EL[0]]*2,rim=False)
    a.part(bez([(32,31),(32,54),(4,54),(7,26)],4.8,2.4),EL[1:],bias=.14)
    a.part(bez([(7,26),(8,20),(13,20),(13,24)],2.4,1.8),EL[1:],bias=.14)
    for x,y in [(26,43),(17,45),(9,37)]: a.line((x-1,y-2),(x+2,y+1),EL[2])
    for s in (-1,1):
        tusk(a,[(32+s*11,31),(32+s*17,33),(32+s*23,29),(32+s*25,22)],1.7)
        tusk(a,[(32+s*9,34),(32+s*15,42),(32+s*24,41),(32+s*28,33)],2.1)
        tusk(a,[(32+s*5,37),(32+s*9,51),(32+s*20,51),(32+s*23,43)],2.6)
    feathers(a,17,[(1,0,1,1,8),(1,11,1,6,6),(-1,11,1,6,6),(1,21,5,11,7),(-1,21,5,11,7)])
    band(a,17,10); drum(a,32,16,5.4,10)
    round_eyes(a,25,39,27,3); cheek(a,19,32); cheek(a,44,32)
    spark(a,[(6,12),(59,38)])
    return a

def voi5():
    a=Art(); base(a)
    drum(a,32,26,27,14); birds(a,32,26,17,(-172,-8,-135,-45))
    import math
    for i in (1,5):
        t=math.radians(-180+i*30)
        c,s=math.cos(t),math.sin(t)
        p=lambda r,o=0: (32+r*math.cos(t+o),26+r*.9*math.sin(t+o))
        side=1 if i>3 else -1 if i<3 else 0
        tusk(a,[p(14),p(21,-.05*side),p(27,.02*side),p(31,.17*side)],2.9)
        pass
    legs(a,46,(23,41),5)
    a.part([ell(32,44,13,10)],EL[1:])
    ears(a,15,31,10,12)
    a.part([ell(32,30,13,12)],EL[1:],bias=.12)
    for s in (-1,1):
        tusk(a,[(32+s*11,34),(32+s*18,34),(32+s*25,30),(32+s*27,23)],1.6)
        tusk(a,[(32+s*8,37),(32+s*14,42),(32+s*23,42),(32+s*26,34)],2.1)
        tusk(a,[(32+s*5,39),(32+s*9,53),(32+s*20,53),(32+s*23,43)],2.8)
    a.part(bez([(32,35),(32,44),(32,50),(39,48)],4.4,2.4),EL[1:],bias=.14)
    for y in (41,45): a.line((30,y),(34,y),EL[2])
    feathers(a,20,[(1,0,5,1,10),(1,9,7,4,11),(-1,9,7,4,11)]); band(a,21,9); drum(a,32,20,4.8,10)
    eyes(a,21,34,25)
    cloud(a,10,57,5); cloud(a,54,57,5)
    spark(a,[(3,40),(61,40)])
    return a

f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
W=Image.new('RGB',(600,800),(34,27,20)); d=ImageDraw.Draw(W)
S='/home/claude/sixfold-td/game/src/sprites/'
voi2().save('L2n'); voi3().save('L3n'); voi5().save('L5n')
for i,(n,p) in enumerate([('Dạng 1 (giữ)',S+'L1.png'),('Dạng 2 mới','L2n.png'),('Dạng 3 mới','L3n.png'),('Pure mới','L5n.png')]):
    x=(i%2)*300; y=(i//2)*400; im=Image.open(p).convert('RGBA')
    d.text((x+150,y+20),n,font=f,fill=(255,211,90),anchor='mm')
    d.rectangle((x+4,y+40,x+296,y+312),fill=(36,58,43)); b=im.resize((im.width*4,im.height*4),0); W.paste(b,(x+150-b.width//2,y+308-b.height),b)
    d.rectangle((x+4,y+318,x+296,y+396),fill=(36,58,43)); W.paste(im,(x+150-im.width//2,y+325),im)
W.save('/home/claude/out/Bo voi.png')
