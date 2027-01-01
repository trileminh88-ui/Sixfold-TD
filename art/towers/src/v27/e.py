from PIL import Image,ImageDraw,ImageFont
OUT=(36,16,28,255)
def C(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))+(255,)
def R(*a): return [C(x) for x in a]   # toi, vua, sang
SKIN=R('#7a3c20','#b96c40','#e29c68'); IRON=R('#2c3246','#5a6684','#9aa8c4'); STEEL=R('#3c4256','#8790a8','#d4dcec')
BRZ=R('#5a3808','#b07a14','#f0bc38'); RED=R('#5c0e10','#a82014','#e4502c'); GRN=R('#10361c','#24702e','#58b83c')
BAM=R('#7a5806','#d8a010','#ffe060'); WOOD=R('#3a1c0e','#74401c','#b07434'); HAIR=R('#140a12','#2e1c24','#54363a')
WH=R('#8a94b0','#d0d8ec','#ffffff'); ROCK=R('#33242a','#65483c','#9c7a54'); WAT=R('#123c7a','#2a7cc8','#8cd0ff'); FIRE=R('#a81c0c','#f46418','#ffe468')
STN=R('#3a3648','#6d6a7e','#a8a4b0')
EL={'F':C('#ef6b4a'),'E':C('#b88a5a'),'N':C('#57b86b'),'L':C('#f2d15c')}
class A:
    def __init__(s): s.im=Image.new('RGBA',(64,64)); s.d=ImageDraw.Draw(s.im)
    def sh(s,pts,m,hi=None,lo=None):
        s.d.polygon(pts,fill=m[1],outline=m[0])
        if hi: s.d.polygon(hi,fill=m[2])
        if lo: s.d.polygon(lo,fill=m[0])
    def limb(s,pts,w,m):
        s.d.line(pts,fill=m[0],width=w+2,joint='curve')
        for x,y in (pts[0],pts[-1]): s.d.ellipse([x-(w+1)/2,y-(w+1)/2,x+(w+1)/2,y+(w+1)/2],fill=m[0])
        s.d.line(pts,fill=m[1],width=w,joint='curve')
        s.d.line([(x-1,y-1) for x,y in pts],fill=m[2],width=max(1,w//3))
    def ln(s,pts,c,w=1): s.d.line(pts,fill=c,width=w)
    def el(s,box,m): s.d.ellipse(box,fill=m[1],outline=m[0])
    def px(s,x,y,c): s.d.point((x,y),fill=c)
    def flame(s,x,y,dx,dy,w):
        nx,ny=-dy,dx; L=(dx*dx+dy*dy)**.5; nx,ny=nx/L*w,ny/L*w
        s.d.polygon([(x+nx*.4,y+ny*.4),(x+dx*.5+nx,y+dy*.5+ny),(x+dx*.6+nx*.2,y+dy*.6+ny*.2),(x+dx,y+dy),(x+dx*.5-nx*.8,y+dy*.5-ny*.8),(x-nx*.4,y-ny*.4)],fill=FIRE[1],outline=FIRE[0])
        s.d.polygon([(x+nx*.15,y+ny*.15),(x+dx*.55,y+dy*.55),(x-nx*.15,y-ny*.15)],fill=FIRE[2])
    def ped(s,els,r):
        s.d.ellipse([32-r,53,32+r,62],fill=STN[0],outline=OUT); s.d.ellipse([32-r,51,32+r,59],fill=STN[1],outline=OUT)
        s.ln([(32-r+5,53),(32+r-9,52)],STN[2])
        for i,e in enumerate(els):
            x=32+(i-1)*8; s.d.rectangle([x-2,59,x+2,62],fill=EL[e],outline=OUT)
    def save(s,n):
        o=Image.new('RGBA',(64,64)); a=s.im.split()[3]; p=a.load()
        for y in range(64):
            for x in range(64):
                if not p[x,y] and any(0<=x+i<64 and 0<=y+j<64 and p[x+i,y+j] for i,j in ((1,0),(-1,0),(0,1),(0,-1))): o.putpixel((x,y),OUT)
        o.alpha_composite(s.im); o.save(n+'.png')
def horsehead(a,x,y):   # x,y = got; dau quay trai, thay ro tai, mat, mom
    a.sh([(x+1,y-1),(x+7,y+1),(x+6,y+7),(x+1,y+9),(x-3,y+9),(x-8,y+12),(x-13,y+11),(x-14,y+6),(x-10,y+4),(x-4,y)],IRON,hi=[(x-3,y+1),(x+2,y),(x-9,y+6),(x-12,y+7),(x-12,y+6),(x-5,y+3)])
    a.sh([(x-1,y),(x-1,y-7),(x+2,y-1)],IRON); a.sh([(x+3,y),(x+5,y-6),(x+6,y+1)],IRON)
    a.d.rectangle([x-4,y+2,x-2,y+4],fill=C('#ffe468'),outline=OUT); a.px(x-12,y+8,OUT); a.px(x-11,y+8,OUT)
    a.ln([(x-12,y+11),(x-7,y+10)],OUT); a.ln([(x-9,y+5),(x-4,y+9),(x+3,y+5)],BRZ[1]); a.px(x-4,y+8,BRZ[2])
def hoof(a,x,y): a.d.rectangle([x-2,y,x+2,y+2],fill=IRON[0],outline=OUT)
def warrior(a,x,y,big):   # x,y = hong; nguoi nghieng ve truoc
    a.sh([(x-6,y-13),(x+5,y-14),(x+7,y-8),(x+3,y+1),(x-4,y+1),(x-6,y-6)],STEEL,hi=[(x-5,y-12),(x-1,y-12),(x-3,y-4),(x-5,y-7)])
    for j in (-10,-7,-4): a.ln([(x-4,y+j),(x+3,y+j)],STEEL[0])
    a.ln([(x-4,y),(x+3,y)],BRZ[1],2); a.el([x-2,y-11,x+2,y-7],BRZ)
    a.sh([(x+3,y-1),(x+8,y+3),(x+4,y+6),(x,y+2)],RED)
    hx,hy=x-3,y-18
    a.el([hx-4,hy-4,hx+3,hy+4],SKIN); a.px(hx-3,hy,OUT); a.px(hx,hy,OUT); a.ln([(hx-3,hy-1),(hx-2,hy-1)],HAIR[0]); a.ln([(hx,hy-1),(hx+1,hy-1)],HAIR[0])
    a.sh([(hx-6,hy-2),(hx-2,hy-7),(hx+1,hy-7),(hx+5,hy-2)],STEEL,hi=[(hx-4,hy-3),(hx-2,hy-6),(hx-1,hy-3)])
    a.ln([(hx-6,hy-2),(hx+5,hy-2)],BRZ[2]); a.sh([(hx-1,hy-7),(hx,hy-11),(hx+4,hy-9),(hx+1,hy-7)],RED)
def giong(k):
    a=A(); a.ped('FEN',[22,27][k])
    if k==0:
        a.limb([(46,40),(52,45),(50,52)],4,IRON); hoof(a,50,52)
        a.limb([(23,42),(23,52)],3,IRON); hoof(a,23,52)
        for i,(dx,dy) in enumerate(((12,1),(10,7))): a.flame(49,37+i*2,dx,dy,3)
        a.sh([(20,36),(28,32),(45,33),(51,38),(49,45),(40,47),(24,46),(19,42)],IRON,hi=[(24,35),(30,34),(44,35),(47,37),(30,37)])
        a.sh([(20,40),(16,29),(18,22),(26,26),(30,34),(25,43)],IRON,hi=[(18,26),(21,26),(22,36),(19,34)])
        horsehead(a,18,21)
        a.limb([(45,43),(43,52)],4,IRON); hoof(a,43,52); a.limb([(28,43),(19,44),(18,49)],3,IRON); hoof(a,18,49)
        for i in range(3): a.flame(22+i*3,24+i*4,6,2,2.4)
        a.flame(5,33,-4,5,3)
        a.sh([(29,32),(40,32),(41,37),(30,38)],RED)
        warrior(a,36,33,0)
        a.limb([(35,34),(30,39),(32,45)],3,IRON); a.sh([(29,44),(34,44),(34,47),(28,47)],WOOD)
        a.ln([(49,3),(37,30)],OUT,4); a.ln([(49,3),(37,30)],STEEL[1],2); a.ln([(48,3),(40,21)],STEEL[2])
        a.limb([(39,23),(44,22),(45,13)],3,SKIN); a.el([43,10,47,14],SKIN)
        a.ln([(29,30),(22,33)],BRZ[2])
    else:
        a.limb([(44,39),(52,44),(46,52)],5,IRON); hoof(a,46,52)
        for dx,dy in ((13,2),(12,9),(8,14)): a.flame(49,37,dx,dy,3.6)
        a.limb([(23,34),(12,35),(14,43)],4,IRON); hoof(a,14,44)
        a.sh([(17,28),(25,23),(40,29),(50,35),(49,43),(40,46),(30,42),(19,36)],IRON,hi=[(22,27),(27,26),(44,34),(47,38),(34,32)])
        a.sh([(17,31),(13,19),(17,12),(25,16),(30,26),(23,37)],IRON,hi=[(15,17),(19,16),(21,28),(17,25)])
        horsehead(a,17,10)
        for i in range(4): a.flame(21+i*2.6,13+i*4.2,7,0,2.8)
        a.flame(4,22,-3,12,4)
        a.limb([(40,42),(38,49),(35,52)],5,IRON); hoof(a,35,52)
        a.limb([(27,38),(16,41),(21,49)],4,IRON); hoof(a,21,49)
        a.sh([(28,27),(42,30),(41,35),(29,33)],RED)
        a.sh([(38,18),(50,19),(60,14),(55,24),(62,30),(48,28),(40,27)],RED,hi=[(40,20),(52,21),(56,18),(50,24),(42,24)])
        warrior(a,36,30,1)
        a.limb([(35,31),(29,35),(32,43)],4,IRON); a.sh([(29,42),(35,42),(35,46),(28,46)],WOOD)
        # bui tre: than manh, xanh, la thua
        STEM=R('#1c4a1c','#5c9c2c','#b4d854')
        a.ln([(45,28),(54,3)],OUT,4); a.ln([(45,28),(54,3)],STEM[1],2); a.ln([(45,27),(54,2)],STEM[2])
        for x,y in ((47,22),(49,16),(51,11)): a.ln([(x-1,y-1),(x+2,y)],STEM[0])
        L=((54,4,-9,1),(54,4,-6,-3),(54,4,8,-2),(54,4,9,4),(52,9,10,7),(52,9,4,11),(50,14,-9,-1),(50,14,-7,5))
        for x,y,dx,dy in L: a.ln([(x,y),(x+dx,y+dy)],GRN[0],2)
        for x,y,dx,dy in L: a.ln([(x,y),(x+dx*.85,y+dy*.85)],GRN[2],1)
        a.limb([(38,19),(45,23),(48,21)],4,SKIN); a.el([46,19,51,24],SKIN)
    return a
def headdress(a,cx,y,big):
    cols=(WH,BRZ,WH,BRZ,WH)
    fan=((-12,-2),(-8,-6),(0,-8),(8,-6),(12,-2)) if big else ((-7,-5),(0,-9),(7,-5))
    for i,(dx,dy) in enumerate(fan):
        x,yy=cx+dx,y+dy; m=cols[i%2]
        a.sh([(cx+dx//4-2,y),(x-1,yy),(x+1,yy),(cx+dx//4+2,y)],m); a.px(x,yy+1,HAIR[1])
    a.d.rectangle([cx-5,y-1,cx+5,y+2],fill=BRZ[1],outline=BRZ[0])
    for i in (-3,0,3): a.px(cx+i,y,BRZ[2])
def hero(a,cx,foot,big):
    w=1 if big else 0
    for s in (-1,1):
        hip=(cx+s*3,foot-13); kn=(cx+s*(6+w),foot-7); ft=(cx+s*(6+w),foot-2)
        a.limb([hip,kn,ft],4+w,SKIN); a.ln([(ft[0]-2,ft[1]-2),(ft[0]+2,ft[1]-2)],BRZ[2])
        a.sh([(ft[0]-2,ft[1]),(ft[0]+2,ft[1]),(ft[0]+2+s,ft[1]+2),(ft[0]-2+s,ft[1]+2)],SKIN)
    ty=foot-27-w*2   # vai
    a.sh([(cx-8-w,ty),(cx+8+w,ty),(cx+6,ty+7),(cx+4,ty+14),(cx-4,ty+14),(cx-6,ty+7)],SKIN,hi=[(cx-7,ty+1),(cx-2,ty+1),(cx-4,ty+8),(cx-5,ty+6)])
    a.ln([(cx-3,ty+10),(cx+3,ty+10)],SKIN[0]); a.ln([(cx,ty+8),(cx,ty+12)],SKIN[0])
    a.d.rectangle([cx-4,ty+2,cx+4,ty+7],fill=BRZ[1],outline=BRZ[0]); a.el([cx-2,ty+3,cx+2,ty+6],[BRZ[0],BRZ[2],BRZ[2]])
    a.ln([(cx-7,ty),(cx-4,ty+2)],BRZ[0]); a.ln([(cx+7,ty),(cx+4,ty+2)],BRZ[0])
    a.sh([(cx-6,ty+13),(cx+6,ty+13),(cx+7,ty+17),(cx-7,ty+17)],GRN,hi=[(cx-5,ty+14),(cx-1,ty+14),(cx-2,ty+15),(cx-5,ty+15)])
    a.sh([(cx-3,ty+16),(cx+3,ty+16),(cx+4,ty+23+w),(cx,ty+25+w),(cx-4,ty+23+w)],RED,hi=[(cx-2,ty+17),(cx,ty+17),(cx-1,ty+22),(cx-2,ty+21)])
    a.ln([(cx-6,ty+14),(cx+6,ty+14)],BRZ[2])
    hy=ty-6
    a.sh([(cx-5,hy-2),(cx+5,hy-2),(cx+6,hy+5),(cx-6,hy+5)],HAIR)
    a.el([cx-4,hy-4,cx+4,hy+5],SKIN)
    a.ln([(cx-3,hy),(cx-1,hy)],HAIR[0]); a.ln([(cx+1,hy),(cx+3,hy)],HAIR[0]); a.px(cx-2,hy+1,OUT); a.px(cx+2,hy+1,OUT)
    if big: a.sh([(cx-2,hy+3),(cx+2,hy+3),(cx,hy+7)],HAIR)
    headdress(a,cx,hy-5,big)
    return ty
def staff(a,x,y0,y1,big):
    a.ln([(x,y0),(x,y1)],OUT,4); a.ln([(x,y0),(x,y1)],WOOD[1],2); a.ln([(x-1,y0),(x-1,y1)],WOOD[2])
    a.el([x-4,y0-5,x+3,y0+2],BRZ); a.el([x-2,y0-3,x+1,y0],[GRN[0],C('#b4f468'),GRN[2]])
def sontinh(k):
    a=A(); a.ped('LEN',[22,27][k])
    if k==0:
        a.sh([(40,56),(49,33),(54,42),(57,38),(62,56)],ROCK,hi=[(41,54),(49,35),(48,46)]); a.sh([(45,41),(49,33),(53,41),(50,39),(48,43)],GRN)
        ty=hero(a,30,55,0)
        staff(a,14,18,54,0)
        a.limb([(23,ty+2),(17,ty+7),(14,ty+6)],4,SKIN); a.el([12,ty+4,17,ty+9],SKIN); a.ln([(17,ty+4),(19,ty+7)],BRZ[2],2)
        a.limb([(37,ty+2),(42,ty+8),(41,ty+15)],4,SKIN); a.ln([(40,ty+6),(44,ty+5)],BRZ[2],2)
    else:
        # nui dang len giua song nuoc
        a.sh([(6,56),(13,42),(19,46),(25,40),(32,43),(40,39),(47,45),(52,40),(58,56)],ROCK,hi=[(9,53),(13,44),(18,49),(25,42),(23,52)])
        for x,y in ((13,42),(25,40),(40,39),(52,40)): a.sh([(x-4,y+6),(x,y),(x+4,y+6),(x+1,y+4),(x-1,y+7)],GRN)
        for x in (3,13,43,53): a.sh([(x,56),(x+2,50),(x+5,48),(x+8,51),(x+5,51),(x+6,54),(x+10,56)],WAT,hi=[(x+2,53),(x+4,50),(x+6,49),(x+4,52)])
        for x,y in ((1,30),(48,33)): a.d.ellipse([x,y,x+13,y+5],fill=WH[1],outline=WH[0]); a.d.ellipse([x+3,y-3,x+9,y+3],fill=WH[2])
        a.sh([(23,16),(41,16),(48,42),(38,38),(32,44),(26,38),(16,42)],GRN,hi=[(23,19),(27,19),(22,36),(20,38)])
        ty=hero(a,32,50,1)
        staff(a,12,11,51,1)
        a.limb([(23,ty+2),(16,ty+6),(12,ty+4)],5,SKIN); a.el([10,ty+2,15,ty+7],SKIN); a.ln([(17,ty+3),(19,ty+7)],BRZ[2],2)
        a.limb([(41,ty+2),(49,ty+2),(51,ty-6)],5,SKIN); a.ln([(45,ty),(45,ty+5)],BRZ[2],2); a.el([49,ty-10,54,ty-5],SKIN)
        # sach uoc bay tren tay
        a.sh([(44,2),(51,4),(51,11),(44,9)],RED); a.sh([(58,2),(51,4),(51,11),(58,9)],RED)
        a.d.polygon([(45,3),(50,5),(50,9),(45,8)],fill=C('#fff0c0')); a.d.polygon([(57,3),(52,5),(52,9),(57,8)],fill=C('#ffe49c'))
        for x,y in ((40,5),(61,13),(55,0),(47,14)): a.ln([(x-1,y),(x+1,y)],BRZ[2]); a.ln([(x,y-1),(x,y+1)],BRZ[2])
    return a
for n,s in (('g1',giong(0)),('g2',giong(1)),('s1',sontinh(0)),('s2',sontinh(1))): s.save(n)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
s=Image.new('RGB',(760,900),(38,52,44)); d=ImageDraw.Draw(s)
def put(n,x,y,sz,res=Image.NEAREST):
    im=Image.open(n+'.png').resize((sz,sz),res); s.paste(im,(x,y),im)
for row,(t,ns) in enumerate((('Thánh Gióng · giáp sắt, nón sắt, ngựa sắt',('g1','g2')),('Sơn Tinh · dáng người Đông Sơn',('s1','s2')))):
    y=row*370; d.text((20,y+12),t,font=ImageFont.truetype(F,26),fill=(255,255,255))
    for i,n in enumerate(ns): put(n,28+i*380,y+46,320)
d.text((24,752),'Cỡ thật trên điện thoại',font=ImageFont.truetype(F,22),fill=(255,255,255))
for i,n in enumerate(('g1','g2','s1','s2')): put(n,24+i*62,810,45,Image.LANCZOS); put(n,320+i*106,790,96,Image.LANCZOS)
s.save('giong va son tinh.png')
