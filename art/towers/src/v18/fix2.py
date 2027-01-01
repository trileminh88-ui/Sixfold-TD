exec(open('d1.py').read().split("ROWS=[")[0])
LR=['#4a0a14','#8a1620','#c42a1c','#ee5420','#ff9030']   # lua
GO=['#6a3408','#a8600c','#e09a18','#ffcc34','#fff08c']   # vang
def poly(a,pts,col): a.poly([(int(x),int(y)) for x,y in pts],col)
def zig(a,pts,w=1.6):   # tia set
    for p,q in zip(pts,pts[1:]): a.part([cap(*p,*q,w,w*.8)],GD[3:],flat=0,rim=False)
    for p,q in zip(pts,pts[1:]): a.line((round(p[0]),round(p[1])),(round(q[0]),round(q[1])),'#ffffff')
def bolt2(a,x,y,k=1.0,flip=False):   # tia set sac canh
    sh=[(6,0),(-2,10),(2,10),(-4,21),(9,7),(5,7),(11,0)]
    P=[(x+(-px if flip else px)*k, y+py*k) for px,py in sh]
    for dx,dy in ((-1,0),(1,0),(0,-1),(0,1),(-1,-1),(1,1),(-1,1),(1,-1)): poly(a,[(px+dx,py+dy) for px,py in P],'#1c1240')
    poly(a,P,'#ffe81f')
    d=-1 if flip else 1
    for p,q in (((7,1),(1,9)),((1,9),(5,8)),((5,8),(-2,18))):
        a.line((int(x+d*p[0]*k),int(y+p[1]*k)),(int(x+d*q[0]*k),int(y+q[1]*k)),'#fffde0')
def feather(a,p,r,ramp,tip=True):
    a.part(bez(p,r,.7),ramp[1:],bias=.16)
    q=bez(p,r*.35,.2)
    a.part(q[2:-2],GO[2:],bias=.15,rim=False)
def lac(k):
    a=Art(); ped2(a,GD[3],RD[3],[17,21,24][k])
    if k==0:
        for x in (29,38):
            a.part([cap(x,47,x,54,1.5)],GO[:4]); a.line((x-4,55),(x+2,55),GO[2]); a.px(x-4,54,GO[3])
        for p in ([(41,42),(50,40),(54,34),(58,31)],[(42,45),(50,47),(55,44),(60,43)]): feather(a,p,3.4,LR)
        a.part([ell(35,42,11,9.4)],LR,bias=.14); a.part([ell(31,45,7,5)],CR[1:],rim=False,bias=.12)
        a.part(bez([(34,39),(44,36),(46,44),(38,47)],4.2,1.2),GO[1:],bias=.14)
        for y in (41,44): a.line((38,y),(42,y-1),GO[1])
        a.part([ell(27,30,10.6,10)],LR,bias=.24); a.part([ell(25,35,6.4,3.6)],CR[1:],rim=False,bias=.15)
        a.part(bez([(19,31),(13,32),(8,34),(4,38)],2.8,.6),GO[1:],bias=.2); a.line((8,35),(17,33),GO[1])
        bolt2(a,29,3,.9)
        eye(a,24,28,4); cheek(a,29,33); return a
    if k==1:
        # duoi dai hinh tia set
        for p in ([(40,38),(50,34),(54,26),(62,22)],[(42,41),(54,40),(56,34),(63,33)],[(41,44),(50,48),(57,44),(62,48)]): feather(a,p,4.2,LR)
        for x,kx in ((30,28),(38,41)):
            a.part([cap(x,43,kx,48,1.7),cap(kx,48,x,54,1.4)],GO[:4]); a.line((x-5,55),(x+1,55),GO[2]); a.px(x-5,54,GO[3])
        a.part([ell(35,37,13,9,.22)],LR,bias=.14); a.part(bez([(23,36),(28,45),(38,45),(45,42)],3.4,1.4),CR[1:],bias=.1)
        for i,(x,y) in enumerate([(52,45),(55,40),(54,34)]): a.part(bez([(32,33),(40,30+i*3),(46,36+i*3),(x,y)],3.8-i*.5,.6),GO[1:],bias=.16)
        a.part(bez([(28,34),(19,30),(29,24),(23,17)],5.4,3.8),LR,bias=.2)
        a.part(bez([(26,33),(20,28),(25,24),(21,20)],1.6,1),CR[1:],rim=False,bias=.15)
        hx,hy=23,16
    else:
        # canh lon gio cao phia sau
        # canh lon: mang canh dac, long xep lop, dau long vang
        for i,(x,y) in enumerate([(62,27),(63,19),(60,11),(54,5),(46,2)]):
            a.part([cap(38+i*.6,30-i,x,y,4.6,1.4)],GO[1:],bias=.18)
        for i,(x,y) in enumerate([(55,30),(57,22),(54,15),(48,9),(42,8)]):
            a.part([cap(36+i*.4,33-i,x,y,4.8,2)],LR[1:],bias=.16)
        a.part(bez([(34,35),(34,20),(40,13),(46,11)],5.6,3.4),LR[1:],bias=.22)
        a.part(bez([(36,32),(37,23),(41,17),(46,14)],2,.8),GO[2:],bias=.2,rim=False)
        for p in ([(40,42),(52,44),(58,38),(63,40)],[(39,45),(48,54),(56,50),(62,56)],[(38,45),(42,54),(46,52),(50,57)]): feather(a,p,3.8,LR)
        for x,kx in ((27,25),(35,37)):
            a.part([cap(x,45,kx,50,1.7),cap(kx,50,x,54,1.4)],GO[:4]); a.line((x-5,55),(x+1,55),GO[2])
        a.part([ell(33,39,12,9,.25)],LR,bias=.16); a.part(bez([(22,38),(27,47),(36,47),(43,44)],3.6,1.4),CR[1:],bias=.12)
        for x,y in [(30,39),(35,41),(39,39)]: a.line((x-2,y-2),(x,y),GD[3]); a.line((x,y),(x+2,y-2),GD[3])
        a.part(bez([(27,36),(18,32),(28,26),(21,19)],5.6,4),LR,bias=.22)
        a.part(bez([(25,35),(19,30),(24,26),(19,22)],1.8,1),CR[1:],rim=False,bias=.15)
        hx,hy=21,18
    if k==1: bolt2(a,8,34,.75)
    # mao vuot ra sau
    for p,r in ([([(hx+3,hy-5),(hx+11,hy-13),(hx+19,hy-8),(hx+26,hy-13)],3),([(hx+5,hy-2),(hx+14,hy-6),(hx+18,hy),(hx+25,hy-2)],2.4)]): a.part(bez(p,r,.6),GO[1:],bias=.2)
    a.part([ell(hx,hy,8.8,8.2)],LR,bias=.28); a.part([ell(hx-2,hy+4,5.4,3)],CR[1:],rim=False,bias=.18)
    a.part(bez([(hx-6,hy),(hx-12,hy+1),(hx-17,hy+4),(hx-20,hy+9)],2.8,.6),GO[1:],bias=.2); a.line((hx-15,hy+3),(hx-8,hy+2),GO[1])
    eye(a,hx-2,hy-2,3); a.line((hx-6,hy-7),(hx+2,hy-5),GO[3]); cheek(a,hx+1,hy+3)
    if k==2:
        bolt2(a,8,32,1.05); bolt2(a,53,25,.8,True); spark(a,[(6,5),(30,4)])
    return a
def flame(a,x,y,dx,dy,r):
    a.part(bez([(x,y),(x+dx*.2,y+dy*.7),(x+dx*.9,y+dy*.3),(x+dx,y+dy)],r,.5),LR[1:],bias=.16)
    a.part(bez([(x,y),(x+dx*.2,y+dy*.6),(x+dx*.6,y+dy*.35),(x+dx*.7,y+dy*.75)],r*.45,.3),GO[2:],bias=.2,rim=False)
def scales(a,H,col):
    for (x,y) in H:
        u=(x+(y//4%2)*3)%6; v=y%4
        if (v==2 and u in (1,2,3)) or (v==1 and u in (0,4)): a.px(x,y,col)
def head_lan(a,hx,hy,k):
    s=[1.0,.95,1.02][k]
    # bom lua
    for dx,dy,ex,ey,r in [(5,-6,12,-7,3.6),(8,-1,13,-2,3.8),(7,5,12,3,3.4),(0,-8,8,-9,3)][:(2 if k==0 else 4)]: flame(a,hx+dx*s,hy+dy*s,ex,ey,r)
    a.part([ell(hx,hy,9.6*s,9*s)],GO,bias=.18)
    a.part([ell(hx-6,hy+4,7*s,4.8*s,-.15)],GO,bias=.26)            # mom rong
    a.part(bez([(hx-12,hy+6),(hx-8,hy+9),(hx-3,hy+9),(hx+2,hy+7)],2,1.4),CR[1:],bias=.2)
    a.px(hx-11,hy+2,GO[0]); a.px(hx-10,hy+2,GO[0])
    a.line((hx-12,hy+6),(hx-3,hy+7),OUT); a.px(hx-10,hy+7,'#ffffff'); a.px(hx-6,hy+8,'#ffffff')
    for d,ex in ((-1,-7),(1,11)): a.part([cap(hx+d*5,hy-6,hx+ex,hy-10,2.6,.7)],GO,bias=.2)
    if k==0:
        a.part([cap(hx-1,hy-8,hx-2,hy-14,2.4,.8)],TE[2:],bias=.2)
    else:
        a.part(bez([(hx-1,hy-8),(hx-5,hy-13),(hx-2,hy-18),(hx+5,hy-18)],2.8,.6),TE[1:],bias=.22)
        a.part([cap(hx-3,hy-14,hx-8,hy-16,1.5,.6)],TE[1:],bias=.22)
        if k==2: a.part(bez([(hx+3,hy-7),(hx+7,hy-14),(hx+11,hy-13),(hx+14,hy-18)],2.4,.6),TE[1:],bias=.18)
        a.part(bez([(hx-11,hy+4),(hx-17,hy+2),(hx-18,hy+9),(hx-14,hy+12)],1.2,.5),GO[2:],bias=.2)
    eye(a,hx-3,hy-2,[4,3,3][k]); eye(a,hx+5,hy-2,[3,3,3][k]) if k==0 else None
    if k: a.line((hx-8,hy-7),(hx+1,hy-5),LR[1]); a.line((hx-8,hy-8),(hx,hy-6),LR[3])
    cheek(a,hx+2,hy+3)
def baby_head(a,hx,hy):   # nhin thang, hai mat bang nhau
    for d in (-1,1):
        flame(a,hx+d*8,hy-2,d*9,-7,3)
        a.part([cap(hx+d*7,hy-6,hx+d*13,hy-9,2.8,.8)],GO,bias=.22)
    a.part([ell(hx,hy,12,10)],GO,bias=.22)
    a.part([ell(hx,hy+5,7.4,4.6)],CR[1:],rim=False,bias=.2)
    a.part([cap(hx,hy-9,hx,hy-16,2.6,.9)],TE[2:],bias=.2)
    for x in (hx-6,hx+6): eye(a,x,hy-1,3)
    a.px(hx-2,hy+4,GO[0]); a.px(hx+2,hy+4,GO[0]); a.line((hx-2,hy+7),(hx+2,hy+7),OUT)
    cheek(a,hx-11,hy+4); cheek(a,hx+9,hy+4)
def lan(k):
    a=Art(); ped2(a,GD[3],TN[3],[17,22,25][k])
    if k==0:
        flame(a,40,47,16,-12,4.4)
        a.part([ell(33,46,9,8)],GO,bias=.16)
        for x in (24,42): a.part([ell(x,51,4.6,4)],GO,bias=.12); a.part([ell(x,54,3.6,1.8)],BR[1:])
        for x in (29,37): a.part([cap(x,45,x,53,2.8,2.6)],GO,bias=.24); a.part([ell(x,54,3,1.8)],BR[1:])
        a.part([ell(33,45,4.4,5)],CR[1:],rim=False,bias=.2)
        baby_head(a,33,33); return a
    if k==1:
        flame(a,47,40,14,-18,5); flame(a,47,43,15,-6,3.6)
        for x,hx_,hy_ in [(44,49,53),(49,55,49)]: a.part([cap(x,42,hx_,48,3.4,2.4),cap(hx_,48,hx_-1,hy_,2.4,2)],OC,bias=.18); a.part([ell(hx_-1,hy_+1,2.6,1.8)],BR[1:])
        H=a.part([ell(40,41,12,8.6,-.18)],GO,bias=.16); scales(a,{p:1 for p in H if p[1]<44},GO[1])
        a.part(bez([(30,45),(36,51),(44,50),(50,45)],2.4,1.4),CR[1:],bias=.12)
        a.part([cap(34,43,35,53,3.6,2.4)],GO,bias=.2); a.part([ell(35,54,3,1.8)],BR[1:])
        a.part(bez([(30,44),(21,43),(18,47),(21,51)],3.6,2.2),GO,bias=.26); a.part([ell(21,52,3,1.8)],BR[1:])
        a.part(bez([(34,39),(28,36),(28,30),(25,26)],6.6,5),GO,bias=.2)
        for i in range(4): a.line((24-i%2+i,32+i*3),(29+i,31+i*3),LR[3])
        flame(a,29,28,14,-2,3.6); flame(a,32,34,13,0,3.4)
        head_lan(a,24,24,1); return a
    # dang 3: dung chom, dang cao
    flame(a,45,45,17,-30,6.4); flame(a,47,49,15,-14,4.6); flame(a,46,40,13,-36,4)
    for x,y,r in [(12,52,5),(20,55,4.4),(45,55,4.4),(53,52,5)]: a.part([ell(x,y,r,r*.7)],CR[1:],bias=.14)
    for x,hx_,c in [(40,46,OC),(34,33,GO)]:
        a.part([cap(x,41,x+7,46,4.6,3.2),cap(x+7,46,hx_,53,3,2.4)],c,bias=.18); a.part([ell(hx_,54,3.4,2)],BR[1:]); flame(a,hx_+3,51,8,-7,2.4)
    H=a.part([cap(38,42,29,29,9,7.4)],GO,bias=.16); scales(a,H,GO[1])
    a.part(bez([(24,31),(24,40),(30,47),(38,49)],3.4,2),CR[1:],bias=.14)
    for i in range(5): a.line((24+i*2,33+i*3),(28+i*2,32+i*3),CR[0])
    a.part(bez([(31,36),(22,42),(13,37),(12,31)],4,2.2),OC,bias=.2); a.part([ell(12,30,3,2)],BR[1:])
    a.part(bez([(28,32),(18,36),(10,40),(8,46)],3.8,2.2),GO,bias=.28); a.part([ell(8,47,3,2)],BR[1:]); flame(a,12,43,9,3,2.2)
    a.part(bez([(30,32),(30,26),(28,23),(25,21)],7,5.4),GO,bias=.2)
    for i in range(3): a.line((26+i,22+i*3),(32+i,21+i*3),LR[3])
    flame(a,31,20,16,-3,4.4); flame(a,34,27,16,1,4); flame(a,35,33,14,5,3.2)
    head_lan(a,22,19,2)
    a.part(bez([(23,32),(27,38),(34,35),(37,28)],1.6,1.6),RD[1:]); a.part([ell(27,37,3,3)],GD[2:],bias=.3)
    spark(a,[(5,14),(59,44),(5,24)]); return a
MAU={'A':(['#3a1a10','#6e3018','#a85024','#d87c34','#f4ac58'],['#8a5408','#c88a10','#f2bc20','#ffe04c','#fff6b0']),
     'B':(['#3a2a14','#6a4c20','#9a7430','#c4a048','#e8cc7c'],['#14584c','#1f8a70','#34bc94','#74e2bc','#c4fae4']),
     'C':(['#6a5a50','#a8988a','#d8cab8','#f2e8d6','#fffaf0'],['#6a2c08','#a8500c','#e07c14','#ffac30','#ffd878'])}
def rgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def tint(name,m):
    body,mane=MAU[m]; mp={}
    for old,new in zip(LR,mane): mp[rgb(old)]=rgb(new)
    for old,new in zip(GO,body): mp[rgb(old)]=rgb(new)
    im=Image.open(name).convert('RGBA'); px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,al=px[x,y]
            if al and (r,g,b) in mp: px[x,y]=mp[(r,g,b)]+(al,)
    return im
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24)
W=Image.new('RGB',(900,2*298+40),(34,27,20)); d=ImageDraw.Draw(W)
for i,h in enumerate(['Dạng 1','Dạng 2','Dạng 3','Cỡ thật']): d.text(([130,400,670,848][i],20),h,font=f,fill=(243,232,210),anchor='mm')
for r,(n,fn,key) in enumerate([('Electricity · Chim Lạc (Quang + Hỏa)',lac,'lac'),('Quark · Kỳ lân (Quang + Thổ)',lan,'lan')]):
    y=40+r*298; d.text((8,y+16),n,font=f,fill=(255,211,90),anchor='lm'); d.rectangle((798,y+34,897,y+294),fill=(63,107,52))
    for k in range(3):
        fn(k).save(f'{key}{k+1}'); im=tint(f'{key}{k+1}.png','A') if key=='lan' else Image.open(f'{key}{k+1}.png').convert('RGBA'); im.save(f'{key}{k+1}.png'); x=k*264
        d.rectangle((x+3,y+34,x+263,y+294),fill=(63,107,52)); b=im.resize((256,256),0); W.paste(b,(x+5,y+36),b)
        s=im.resize((60,60),Image.LANCZOS); W.paste(s,(818,y+50+k*80),s)
W.save('chim lac va ky lan.png')
