import math
exec(open('g.py').read().split("names=[('thuy'")[0])
ROBER=R('#5c0a14','#c02420','#f46a48'); LEAF=R('#123c14','#2c8030','#74c44c'); BARK=R('#2c1808','#62401c','#9c7038')
GOLD=R('#8a4c00','#ffc018','#fff49c'); SILK=R('#2c1458','#6c3cb0','#b48cf0'); SKY=R('#3a4c74','#7c94c0','#c8d8f4')
TIG=R('#7a3000','#f08018','#ffc058')
def topknot(a,cx,hy): a.el([cx-3,hy-9,cx+3,hy-3],HAIR)
def hair(a,cx,hy,w=5,h=4): a.sh([(cx-w,hy-2),(cx+w,hy-2),(cx+w+1,hy+h),(cx-w-1,hy+h)],HAIR)
def robe(a,cx,ty,m,trim):
    torso(a,cx,ty,0,m)
    a.sh([(cx-6,ty+12),(cx+6,ty+12),(cx+10,50),(cx+2,48),(cx,ty+17),(cx-2,48),(cx-10,50)],m,hi=[(cx-5,ty+14),(cx-3,ty+14),(cx-6,47),(cx-8,47)])
    a.ln([(cx-4,ty+1),(cx,ty+7),(cx+4,ty+1)],trim,2); a.ln([(cx-6,ty+12),(cx+6,ty+12)],GOLD[1],3)
# ---- Tao Quan: mu canh chuon, kieng ba chan
def tao(k):
    a=A(); a.ped('DFE',[22,27][k])
    cx=22; ty=[26,25][k]
    if k:
        for x,h in ((36,26),(46,36),(57,24)): a.flame(x,48,0,-h,7)
        a.flame(6,50,-2,-18,4)
    legs(a,cx,52,0,SKIN); robe(a,cx,ty,ROBER,GOLD[2])
    hy=ty-5
    hair(a,cx,hy); face(a,cx,hy,HAIR)
    a.sh([(cx-5,hy-2),(cx-4,hy-7),(cx+4,hy-7),(cx+5,hy-2)],R('#0c0810','#2c2438','#5c5070')); a.sh([(cx-3,hy-7),(cx-2,hy-10),(cx+2,hy-10),(cx+3,hy-7)],R('#0c0810','#2c2438','#5c5070'))
    for s in (-1,1): a.el([cx+s*10-4,hy-6,cx+s*10+4,hy-2],GOLD); a.ln([(cx+s*5,hy-4),(cx+s*7,hy-4)],GOLD[1],2)
    a.el([cx-2,hy-6,cx+2,hy-3],GOLD)
    # kieng ba chan + noi
    y=39
    a.flame(47,55,0,-[12,15][k],5); a.flame(43,55,-1,-9,3); a.flame(52,55,1,-9,3)
    for x0,x1 in ((38,35),(47,47),(56,59)): line(a,[(x0,y),(x1,55)],IRON[2],2)
    a.d.ellipse([36,y-3,58,y+3],outline=OUT,width=4); a.d.ellipse([37,y-2,57,y+2],outline=IRON[2],width=2)
    a.sh([(39,y-9),(55,y-9),(53,y-3),(49,y-1),(45,y-1),(41,y-3)],BRZ,hi=[(41,y-7),(43,y-7),(43,y-3),(42,y-4)]); a.d.ellipse([38,y-11,56,y-7],fill=BRZ[0],outline=OUT)
    a.limb([(cx+7,ty+2),(cx+12,ty+9),(cx+17,ty+4)],4,ROBER); hand(a,cx+17,ty+4)
    a.limb([(cx-7,ty+2),(cx-12,ty+9),(cx-8,ty+14)],4,ROBER); hand(a,cx-8,ty+14)
    if k: spark(a,[(8,12),(36,8),(60,8),(30,18)],LIT[2])
    return a
def line(a,pts,c,w=1): a.ln(list(pts),OUT,w+2); a.ln(list(pts),c,w)
def leaves(a,pts,r=5):
    for x,y in pts: a.el([x-r,y-r+1,x+r,y+r-1],LEAF); a.d.ellipse([x-r+1,y-r+1,x,y-1],fill=LEAF[2])
# ---- Chu Cuoi: cay da, trang
def cuoi(k):
    a=A(); a.ped('LDN',[22,27][k])
    cx=24; ty=[27,26][k]
    if k:
        a.el([2,0,46,42],R('#b88c20','#ffe26c','#fff8c8'))
        for x,y,r in ((11,12,3),(36,8,2),(8,27,2),(38,29,3)): a.d.ellipse([x-r,y-r,x+r,y+r],fill=C('#f0c440'))
    # cay da
    for pts,w in (([(50,54),(49,34),(51,20)],6),([(49,34),(43,24)],3),([(51,28),(58,20)],3)): a.limb(pts,w,BARK)
    for x in (44,55,58): a.ln([(x,22),(x+(x>50)-(x<50),44)],OUT,3); a.ln([(x,22),(x+(x>50)-(x<50),44)],BARK[2])
    leaves(a,[(43,21),(58,18),(50,12),(56,27),(44,12)] if k==0 else [(41,21),(59,17),(50,9),(57,28),(42,11),(57,7),(49,20)],6)
    legs(a,cx,52,0,SKIN); torso(a,cx,ty,0,CLOTH); khố(a,cx,ty,CLOTH,SKY)
    hy=ty-5
    hair(a,cx,hy); face(a,cx,hy); topknot(a,cx,hy); a.ln([(cx-5,hy-3),(cx+5,hy-3)],SKY[2],2)
    axe(a,11,ty-7,17,50,0)
    a.limb([(cx-7,ty+2),(cx-11,ty+10),(15,ty+8)],4,SKIN); hand(a,15,ty+8)
    a.limb([(cx+7,ty+2),(cx+13,ty+9),(cx+17,ty+3)],4,SKIN); hand(a,cx+18,ty+3)
    if k: spark(a,[(3,40),(62,38),(30,2)],LIT[2])
    return a
def cloud2(a,x,y,m=SKY):
    for dx,dy,r in ((0,3,5),(7,0,7),(15,3,5),(8,5,6)): a.el([x+dx-r,y+dy-r,x+dx+r,y+dy+r],m)
    for dx,dy,r in ((0,3,4),(7,0,6),(15,3,4),(8,5,5)): a.d.ellipse([x+dx-r,y+dy-r,x+dx+r,y+dy+r],fill=m[1])
    a.d.ellipse([x+3,y-5,x+10,y],fill=m[2])
# ---- Than Mua: binh nuoc, may
def mua(k):
    a=A(); a.ped('LDW',[22,27][k])
    cx=24; ty=[25,24][k]
    legs(a,cx,48,0,SKIN,11); robe(a,cx,ty,SKY,WH[2]) if False else None
    torso(a,cx,ty,0,SKY); khố(a,cx,ty,SKY,BLU,21)
    for s in (-1,1): a.d.arc([cx+s*10-9,ty-4,cx+s*10+9,ty+16],180 if s<0 else 270,270 if s<0 else 360,fill=SILK[2],width=2)
    hy=ty-5
    hair(a,cx,hy,6,7); face(a,cx,hy,WH); a.sh([(cx-5,hy-2),(cx,hy-9),(cx+5,hy-2)],SILK,hi=[(cx-3,hy-3),(cx,hy-7),(cx,hy-3)])
    # binh
    jx,jy=45,[20,17][k]
    a.limb([(cx+7,ty+2),(cx+13,ty+5),(jx-6,jy+4)],4,SKY)
    a.sh([(jx-8,jy-2),(jx-2,jy-8),(jx+6,jy-6),(jx+10,jy+1),(jx+6,jy+8),(jx-2,jy+7),(jx-6,jy+4)],BLU,hi=[(jx-2,jy-6),(jx+4,jy-5),(jx,jy-3),(jx-4,jy-1)])
    a.ln([(jx-1,jy-7),(jx+1,jy+7)],GOLD[1],2); hand(a,jx-6,jy+5)
    a.sh([(jx+7,jy),(jx+11,jy+3),(jx+14,jy+10),(jx+14,jy+18),(jx+11,49),(jx+7,53),(jx+6,48),(jx+9,jy+19),(jx+8,jy+11),(jx+5,jy+6)],WAT)
    a.ln([(jx+8,jy+3),(jx+11,jy+9),(jx+12,jy+17),(jx+9,47)],WH[2]); a.ln([(jx+7,jy+7),(jx+9,jy+13)],WAT[2])
    for dx,dy,r in ((3,52,3),(8,54,3),(13,51,2),(0,49,1),(15,45,1)): a.el([jx+dx-r,dy-r,jx+dx+r,dy+r],R('#1c4c8c','#8cd0ff','#ffffff'))
    a.limb([(cx-7,ty+2),(cx-13,ty+5),(cx-14,ty-3)],4,SKY); hand(a,cx-14,ty-4)
    for x,y in ((11,49),(31,50)):
        for dx,r in ((0,3),(5,4),(11,3)): a.el([x+dx-r,y-r+2,x+dx+r,y+r],SKY)
        a.d.ellipse([x+3,y-1,x+7,y+1],fill=SKY[2])
    if k:
        cloud2(a,6,6,R('#2c3860','#50689c','#8ca4d0'))
        for x,y in ((5,19),(13,24),(19,16),(3,30),(11,35),(60,32),(57,43)):
            a.d.polygon([(x,y-3),(x+2,y),(x,y+2),(x-2,y)],fill=WH[2],outline=WAT[1])
        a.ln([(20,10),(17,14),(21,14),(18,20)],LIT[2],1)
    return a
def coin(a,x,y): a.el([x-3,y-2,x+3,y+2],GOLD); a.px(x,y,GOLD[0])
def jar(a,x,y,w,h):
    a.sh([(x+3,y),(x+w-3,y),(x+w,y+5),(x+w-1,y+h-3),(x+w-4,y+h),(x+4,y+h),(x+1,y+h-3),(x,y+5)],R('#3a1408','#8a3418','#c8643c'),hi=[(x+3,y+3),(x+5,y+3),(x+4,y+h-3),(x+2,y+h-5)])
    for i in range(x+3,x+w-2,4): coin(a,i,y-1)
    for i in range(x+5,x+w-4,4): coin(a,i,y-4)
    a.d.rectangle([x+w//2-3,y+5,x+w//2+3,y+11],fill=GOLD[1],outline=GOLD[0]); a.d.rectangle([x+w//2-1,y+7,x+w//2+1,y+9],fill=GOLD[0])
# ---- Thach Sung: hu vang
def sung(k):
    a=A(); a.ped('LFE',[22,27][k])
    cx=[22,30][k]; ty=[25,21][k]
    if k==0:
        legs(a,cx,52,1,SILK)
    else:
        a.sh([(4,57),(16,40),(26,36),(40,38),(50,42),(61,57)],GOLD,hi=[(16,42),(25,37),(30,39),(20,48),(10,55)])
        for x,y in ((10,52),(18,46),(26,52),(36,47),(44,54),(52,50),(30,41),(48,44),(56,55),(15,55)): coin(a,x,y)
    robe(a,cx,ty,SILK,GOLD[2]) if k==0 else (torso(a,cx,ty,1,SILK), a.ln([(cx-4,ty+1),(cx,ty+7),(cx+4,ty+1)],GOLD[2],2), a.ln([(cx-6,ty+13),(cx+6,ty+13)],GOLD[1],3))
    hy=ty-5
    hair(a,cx,hy); face(a,cx,hy)
    a.ln([(cx-3,hy+3),(cx-6,hy+6)],OUT); a.ln([(cx+3,hy+3),(cx+6,hy+6)],OUT)
    a.sh([(cx-6,hy-2),(cx-5,hy-7),(cx+5,hy-7),(cx+6,hy-2)],SILK,hi=[(cx-4,hy-3),(cx-4,hy-6),(cx-1,hy-6),(cx-2,hy-3)]); a.el([cx-2,hy-7,cx+2,hy-3],GOLD)
    if k==0:
        jar(a,38,38,20,17)
        a.limb([(cx+7,ty+2),(cx+13,ty+8),(38,ty+15)],4,SILK); hand(a,38,ty+16)
        a.limb([(cx-7,ty+2),(cx-13,ty+4),(cx-13,ty-4)],4,SILK); hand(a,cx-13,ty-5); coin(a,cx-13,ty-10)
    else:
        a.limb([(cx-7,ty+2),(cx-14,ty),(cx-17,ty-7)],4,SILK); hand(a,cx-17,ty-8)
        a.limb([(cx+7,ty+2),(cx+14,ty),(cx+17,ty-7)],4,SILK); hand(a,cx+17,ty-8)
        jar(a,2,43,16,13); jar(a,46,43,16,13)
        for x,y in ((13,6),(47,5),(9,24),(55,22),(20,2),(41,14)): coin(a,x,y)
        spark(a,[(4,12),(60,12),(30,3),(55,34)],LIT[2])
    return a
def tiger(a):   # ho ngoi, mat nhin thang
    O=TIG
    a.limb([(57,50),(62,42),(59,34)],4,O); a.ln([(60,42),(63,41)],OUT); a.ln([(58,36),(61,35)],OUT)
    a.sh([(38,40),(56,40),(60,52),(57,57),(37,57),(34,50)],O,hi=[(39,42),(46,42),(40,52),(37,50)])
    a.sh([(42,42),(52,42),(50,54),(44,54)],WH)
    for x in (40,54): a.limb([(x,46),(x,54)],5,O); a.el([x-4,53,x+4,58],O)
    for s in (-1,1):
        a.sh([(47+s*5,23),(47+s*11,20),(47+s*11,29)],O); a.sh([(47+s*7,24),(47+s*10,23),(47+s*9,27)],R('#5c1c1c','#c06050','#e89080'))
    a.el([35,23,59,43],O); a.d.ellipse([39,25,52,31],fill=O[2])
    a.el([42,35,52,42],WH)
    for pts in (((47,24),(47,29)),((43,25),(44,28)),((51,25),(50,28)),((36,32),(40,33)),((36,37),(40,37)),((58,32),(54,33)),((58,37),(54,37)),((37,46),(40,47)),((57,46),(54,47))): a.ln(list(pts),OUT,2)
    for s in (-1,1):
        a.sh([(47+s*8,29),(47+s*2,31),(47+s*3,33),(47+s*7,33)],R('#7a5800','#ffe23c','#ffffff')); a.px(47+s*4,31,OUT); a.px(47+s*4,32,OUT)
        a.ln([(47+s*10,27),(47+s*2,30)],OUT,2)
    a.sh([(45,35),(49,35),(47,37)],R('#3a0c0c','#8a2420','#c05048')); a.ln([(47,37),(47,39)],OUT); a.sh([(43,39),(51,39),(49,42),(45,42)],R('#3a0c0c','#8a2420','#c05048'))
    for x in (44,50): a.ln([(x,39),(x,42)],WH[2])
# ---- Than Rung: ao la, re cay, ho
def rung(k):
    a=A(); a.ped('DEN',[22,27][k])
    cx=[30,19][k]; ty=[25,24][k]
    if k==0:
        for s in (-1,1):
            pts=[(cx+s*8,54),(cx+s*17,50),(cx+s*21,41),(cx+s*17,34),(cx+s*22,27)]
            a.limb(pts,3,BARK); leaves(a,[pts[-1]],3); leaves(a,[pts[2]],2)
    a.sh([(cx-7,ty),(cx+7,ty),(cx+13,48),(cx+6,44),(cx,49),(cx-6,44),(cx-13,48)],LEAF)
    legs(a,cx,52,1,SKIN); torso(a,cx,ty,1,SKIN); khố(a,cx,ty,BARK,LEAF)
    for x in (-8,-3,3,8): a.sh([(cx+x-3,ty),(cx+x+3,ty),(cx+x,ty+7)],LEAF,hi=[(cx+x-2,ty+1),(cx+x,ty+1),(cx+x,ty+4)])
    hy=ty-5
    hair(a,cx,hy,6,8); face(a,cx,hy,HAIR)
    for s in (-1,1): line(a,[(cx+s*3,hy-4),(cx+s*7,hy-9),(cx+s*6,hy-13)],BARK[2],2); line(a,[(cx+s*7,hy-9),(cx+s*11,hy-10)],BARK[2],1)
    leaves(a,[(cx-4,hy-5),(cx+4,hy-5),(cx,hy-6)],3)
    sx=cx-14
    line(a,[(sx,ty-6),(sx+1,ty+10),(sx,52)],BARK[2],3); leaves(a,[(sx,ty-8),(sx+3,ty-11)],3)
    a.limb([(cx-8,ty+2),(cx-13,ty+9),(sx,ty+7)],5,SKIN); hand(a,sx,ty+7)
    a.limb([(cx+8,ty+2),(cx+13,ty+9),(cx+13,ty+15)],5,SKIN); hand(a,cx+13,ty+16)
    if k:
        for pts in ([(5,57),(2,48),(6,41),(2,34),(3,27),(8,25)],[(33,55),(36,45),(34,34),(38,23),(46,17),(55,19),(61,25),(58,29)]):
            a.limb(pts,3,BARK); leaves(a,[pts[-1]],3)
        leaves(a,[(2,34),(38,23),(52,18)],3)
        tiger(a)
        pts=[(7,57),(18,53),(27,57),(36,54),(40,56)]; a.limb(pts,3,BARK); leaves(a,[(18,52),(40,56)],3)
        spark(a,[(36,8),(60,14),(4,6)],C('#b4f070'))
    return a
names=[('tao','Táo Quân · Ám + Hỏa + Thổ',tao),('cuoi','Chú Cuội · Quang + Ám + Mộc',cuoi),('mua','Thần Mưa · Quang + Ám + Thủy',mua),('sung','Thạch Sùng · Quang + Hỏa + Thổ',sung),('rung','Thần Rừng · Ám + Thổ + Mộc',rung)]
g=open('g.py').read(); exec("F="+open('f.py').read().split("\nF=")[1].replace("'tru ba dot 1.png'","'tru ba dot 3.png'"))
