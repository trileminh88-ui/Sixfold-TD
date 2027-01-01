import math
exec(open('f.py').read().split("names=")[0])
SEA=R('#101c5c','#2848b0','#6c9cf0'); DGN=R('#0a4434','#16996c','#6ce8b0'); CORAL=R('#7a1c2c','#e0485c','#ff9c98')
MEL=R('#0c3818','#1e7c2c','#78d050'); SAND=R('#8a6420','#d8b060','#ffe8a8'); HAT=R('#8a6a1c','#e8c45c','#fff4b8')
def hand(a,x,y,m=SKIN): a.el([x-3,y-3,x+2,y+2],m)
def wave(a,y,h,k):
    pts=[(4,58),(6,y+4),(12,y),(17,y+4),(23,y+h),(40,y+h),(47,y+3),(53,y-2),(59,y+2),(60,58)]
    a.sh(pts,WAT); a.ln([(6,y+4),(12,y+1),(17,y+4)],WH[2],2); a.ln([(47,y+4),(53,y-1),(59,y+3)],WH[2],2)
    for x in (14,30,46): a.ln([(x,53),(x+5,52),(x+9,54)],WAT[2])
# ---- Thuy Tinh
def thuytinh(k):
    a=A(); a.ped('DWN',[22,27][k])
    cx=34 if k==0 else 38; ty=[23,23][k]
    if k:   # thuy quai troi len
        a.limb([(9,52),(5,40),(9,28),(15,22)],8,DGN)
        a.sh([(8,20),(13,12),(21,12),(25,18),(17,19),(24,24),(19,29),(10,27)],DGN,hi=[(11,19),(14,14),(19,14),(16,17)])
        for x,y in ((5,33),(4,42),(9,17)): a.sh([(x,y),(x-4,y-3),(x+2,y-5)],CORAL)
        a.d.rectangle([14,16,16,18],fill=LIT[1],outline=OUT); a.px(21,19,WH[2]); a.px(22,24,WH[2]); a.px(19,23,WH[2])
    a.sh([(cx-6,ty),(cx+8,ty),(cx+15,44),(cx+6,40),(cx-4,44)],SEA)
    legs(a,cx,48,0,SKIN,12); torso(a,cx,ty,k,SEA); khố(a,cx,ty,SEA,DGN,21)
    for j in (4,8): a.ln([(cx-3,ty+j),(cx,ty+j+2),(cx+3,ty+j)],SEA[2])
    hy=ty-5
    a.sh([(cx-6,hy-3),(cx+6,hy-3),(cx+10,hy+9),(cx+4,hy+6),(cx-8,hy+8)],HAIR); face(a,cx,hy,HAIR)
    for dx,h in ((-4,6),(0,9),(4,6)): a.sh([(cx+dx-2,hy-3),(cx+dx,hy-3-h),(cx+dx+2,hy-3)],CORAL)
    a.ln([(cx-5,hy-3),(cx+5,hy-3)],BRZ[2],2)
    tx=cx+16; top=[9,5][k]
    a.ln([(tx,top+6),(tx,46)],OUT,4); a.ln([(tx,top+6),(tx,46)],BRZ[1],2)
    a.ln([(tx-6,top),(tx-5,top+7),(tx+5,top+7),(tx+6,top)],OUT,4); a.ln([(tx-6,top),(tx-5,top+7),(tx+5,top+7),(tx+6,top)],BRZ[2],2)
    a.ln([(tx,top-3),(tx,top+7)],OUT,4); a.ln([(tx,top-3),(tx,top+7)],BRZ[2],2)
    a.limb([(cx+7,ty+2),(cx+13,ty+9),(tx,ty+5)],4+k,SKIN); hand(a,tx,ty+5)
    a.limb([(cx-7,ty+2),(cx-13,ty+7),(cx-14,ty)],4+k,SKIN); hand(a,cx-14,ty-1)
    wave(a,[42,40][k],8,k)
    spark(a,[(cx-16,ty-6)] if k==0 else [(27,8),(61,30),(30,38)],WAT[2])
    return a
# ---- Lac Long Quan
def llq(k):
    a=A(); a.ped('LWN',[22,27][k])
    cx=[30,27][k]; ty=[24,25][k]
    if k:   # rong Viet sau lung
        body=[(38,52),(50,53),(58,47),(55,40),(47,36),(49,29),(57,25),(57,17),(52,13)]
        for x,y in ((55,51),(62,45),(52,38),(45,32),(54,27),(61,22),(60,15)):
            a.sh([(x-3,y+1),(x+2,y-4),(x+1,y),(x+4,y-1),(x+1,y+3)],FIRE)
        a.limb(body,7,DGN)
        for i in range(len(body)-1):
            (x0,y0),(x1,y1)=body[i],body[i+1]; mx,my=(x0+x1)//2,(y0+y1)//2
            a.ln([(mx-1,my+1),(mx+1,my-1)],LIT[1])
        # bom vang sau dau
        a.sh([(50,7),(62,3),(58,9),(63,12),(57,13),(61,19),(52,16),(48,13)],LIT,hi=[(52,8),(59,5),(56,10),(59,12),(52,13)])
        # dau: tran, mom dai, ham duoi, quay trai
        a.sh([(53,7),(47,5),(43,8),(36,9),(33,7),(31,11),(34,13),(44,13),(52,15)],DGN,hi=[(46,7),(50,8),(46,10),(40,11),(35,10)])
        a.sh([(45,15),(36,18),(38,20),(46,20),(52,17)],DGN)
        a.sh([(35,13),(44,13),(45,15),(37,17)],RED)
        for x in (36,40): a.px(x,14,WH[2]); a.px(x+1,16,WH[2])
        a.d.rectangle([46,8,49,10],fill=LIT[2],outline=OUT); a.px(47,9,OUT)
        for pts in (((49,6),(52,1),(56,0)),((52,2),(51,0)),((45,6),(45,2),(48,0))): a.ln(list(pts),OUT,3); a.ln(list(pts),SAND[2])
        for pts in (((33,10),(27,8),(24,11),(21,10)),((36,19),(31,24),(33,28),(30,31))): a.ln(list(pts),OUT,3); a.ln(list(pts),LIT[1])
        a.el([25,14,32,21],[TEAL[0],WH[2],WH[2]]); a.px(27,16,WAT[2])
    legs(a,cx,52,k,SKIN); torso(a,cx,ty,k+1,DGN)
    for j in (3,6,9,12):
        for x in range(cx-6+(j%2)*2,cx+6,4): a.d.arc([x-2,ty+j-2,x+2,ty+j+2],0,180,fill=DGN[0])
    khố(a,cx,ty,DGN,RED); a.ln([(cx-7,ty+1),(cx+7,ty+1)],BRZ[2],2)
    for s in (-1,1): a.el([cx+s*(9+k)-3,ty-2,cx+s*(9+k)+3,ty+4],BRZ)
    hy=ty-5
    a.sh([(cx-6,hy-2),(cx+6,hy-2),(cx+7,hy+7),(cx-7,hy+7)],HAIR); face(a,cx,hy,HAIR)
    a.sh([(cx-5,hy-2),(cx-7,hy-9),(cx-2,hy-6),(cx,hy-10),(cx+2,hy-6),(cx+7,hy-9),(cx+5,hy-2)],BRZ,hi=[(cx-4,hy-4),(cx,hy-7),(cx+4,hy-4)])
    sx=[11,8][k]
    a.ln([(sx,8),(sx,52)],OUT,4); a.ln([(sx,8),(sx,52)],RED[2],2)
    a.sh([(sx,0),(sx+4,8),(sx,12),(sx-4,8)],STEEL,hi=[(sx,2),(sx,10),(sx-3,8)]); a.sh([(sx-3,12),(sx+3,12),(sx+1,17),(sx-4,18)],RED)
    a.limb([(cx-8,ty+2),(cx-13,ty+10),(sx,ty+6)],4+k,SKIN); hand(a,sx,ty+6)
    a.limb([(cx+8,ty+2),(cx+13,ty+9),(cx+8,ty+13)],4+k,SKIN); hand(a,cx+8,ty+13)
    if k: spark(a,[(20,4),(3,28),(62,32)],LIT[2])
    return a
def non(a,x,y,w,h):
    a.sh([(x,y),(x+w//2,y+h),(x+w//2-2,y+h+2),(x-w//2+2,y+h+2),(x-w//2,y+h)],HAT,hi=[(x,y+2),(x-w//2+3,y+h),(x-3,y+h)])
    for f in (.4,.7): a.ln([(x-int(w*f/2),y+int(h*f)),(x+int(w*f/2),y+int(h*f))],HAT[0])
# ---- Chu Dong Tu
BLU=R('#14306a','#3464c0','#8cc0ff'); PALEBLU=R('#5a7ab0','#b8d4f4','#ffffff')
def cdt(k):
    a=A(); a.ped('LWE',[22,27][k])
    cx=28 if k==0 else 27; ty=[27,25][k]
    if k:
        for an in (195,225,255,285,315,345):
            c,s_=math.cos(math.radians(an)),math.sin(math.radians(an))
            a.ln([(45+c*15,14+s_*10),(45+c*22,14+s_*15)],LIT[2],2)
    sx=46; top=[10,16][k]
    a.ln([(sx,top),(sx,52)],OUT,4); a.ln([(sx,top),(sx,52)],WOOD[2],2)
    if k==0: a.el([sx-4,top-6,sx+4,top+2],[BRZ[0],BRZ[2],LIT[2]])
    else: non(a,sx,5,34,11); a.el([sx-2,1,sx+2,5],[BRZ[0],BRZ[2],LIT[2]])
    legs(a,cx,52,0,SKIN)
    torso(a,cx,ty,0,BLU)
    a.sh([(cx-6,ty+12),(cx+6,ty+12),(cx+10,50),(cx+2,48),(cx,ty+17),(cx-2,48),(cx-10,50)],BLU,hi=[(cx-5,ty+14),(cx-3,ty+14),(cx-6,47),(cx-8,47)])
    a.ln([(cx-4,ty+1),(cx,ty+7),(cx+4,ty+1)],PALEBLU[2],2); a.ln([(cx-6,ty+12),(cx+6,ty+12)],LIT[1],3)
    hy=ty-5
    a.sh([(cx-5,hy-2),(cx+5,hy-2),(cx+6,hy+6),(cx-6,hy+6)],HAIR); face(a,cx,hy,HAIR)
    if k==0: non(a,cx,hy-15,30,10)
    else: a.el([cx-3,hy-9,cx+3,hy-3],HAIR); a.ln([(cx-5,hy-3),(cx+5,hy-3)],LIT[1],2)
    a.limb([(cx+7,ty+2),(cx+12,ty+9),(sx,ty+5)],4,BLU); hand(a,sx,ty+5)
    if k==0:
        a.limb([(cx-7,ty+2),(cx-12,ty+9),(cx-13,ty+15)],4,BLU); hand(a,cx-13,ty+16)
        a.sh([(4,56),(7,50),(12,52),(15,56)],WAT); a.ln([(7,51),(11,53)],WH[2])
    else:
        a.limb([(cx-7,ty+2),(cx-13,ty+4),(cx-16,ty-3)],4,BLU); hand(a,cx-16,ty-4)
        for x,y in ((5,52),(50,52)): a.sh([(x,56),(x+3,50),(x+8,52),(x+10,56)],WAT); a.ln([(x+3,51),(x+7,53)],WH[2])
        spark(a,[(8,14),(62,28),(16,6),(58,44)],LIT[2])
    return a
def melon(a,x,y,r):
    a.el([x-r,y-r+1,x+r,y+r-1],MEL)
    for dx in (-r//2,0,r//2): a.ln([(x+dx,y-r+3),(x+dx+1,y),(x+dx,y+r-3)],MEL[2])
    a.px(x-r+3,y-r+3,WH[2])
def slice_(a,x,y,r):
    a.d.pieslice([x-r,y-r,x+r,y+r],0,180,fill=MEL[1],outline=OUT); a.d.pieslice([x-r+2,y-r+1,x+r-2,y+r-2],0,180,fill=WH[2]); a.d.pieslice([x-r+3,y-r,x+r-3,y+r-3],0,180,fill=RED[2])
    for dx in (-3,0,3): a.px(x+dx,y+2+(dx==0),OUT)
# ---- Mai An Tiem
def mat(k):
    a=A(); a.ped('WEN',[22,27][k])
    cx=[32,26][k]; ty=[24,23][k]
    if k:
        a.sh([(6,56),(14,49),(34,46),(54,48),(61,56)],SAND)
    legs(a,cx,52,0,SKIN); torso(a,cx,ty,0,CLOTH); khố(a,cx,ty,CLOTH,SAND)
    hy=ty-5
    a.sh([(cx-5,hy-2),(cx+5,hy-2),(cx+6,hy+4),(cx-6,hy+4)],HAIR); face(a,cx,hy,HAIR)
    a.el([cx-3,hy-9,cx+3,hy-3],HAIR); a.ln([(cx-5,hy-3),(cx+5,hy-3)],MEL[2],2)
    if k==0:
        a.limb([(cx+7,ty+2),(cx+16,ty+3),(cx+17,ty-5)],4,SKIN); melon(a,cx+17,ty-14,10); hand(a,cx+16,ty-4)
        a.limb([(cx-7,ty+2),(cx-13,ty+9),(cx-8,ty+13)],4,SKIN); hand(a,cx-8,ty+13)
        slice_(a,12,47,8)
    else:
        melon(a,47,47,9); melon(a,57,37,6); melon(a,46,33,8); slice_(a,11,49,9)
        a.limb([(cx-7,ty+2),(cx-11,ty+10),(cx-9,ty+15)],4,SKIN); hand(a,cx-9,ty+16)
        a.limb([(cx+7,ty+2),(cx+15,ty),(cx+15,ty-8)],4,SKIN); melon(a,cx+15,ty-14,7); hand(a,cx+14,ty-8)
        # chim tha hat
        a.sh([(3,12),(9,9),(15,12),(18,10),(16,15),(9,16)],WH,hi=[(6,11),(9,10),(13,12)]); a.sh([(8,11),(4,3),(13,10)],WH)
        a.d.rectangle([1,12,3,13],fill=LIT[1],outline=OUT); a.px(7,12,OUT)
        for x,y in ((5,20),(9,26),(4,31)): a.px(x,y,SAND[2]); a.px(x,y+1,SAND[1])
        spark(a,[(40,6),(60,24)],LIT[2])
    return a
def axe(a,hx,hy,ex,ey,big):
    a.ln([(hx,hy),(ex,ey)],OUT,4); a.ln([(hx,hy),(ex,ey)],WOOD[2],2)
    s=big*2
    a.sh([(hx-1,hy-3),(hx-9-s,hy-7-s),(hx-12-s,hy+2),(hx-9-s,hy+9+s),(hx-1,hy+4)],STEEL,hi=[(hx-9-s,hy-4-s),(hx-10-s,hy+2),(hx-9-s,hy+6+s),(hx-7-s,hy+1)])
    a.ln([(hx-1,hy-3),(hx-1,hy+4)],BRZ[2],2)
# ---- Thach Sanh
def thachsanh(k):
    a=A(); a.ped('LFN',[22,27][k])
    cx=[32,28][k]; ty=[24,23][k]
    # cung deo lung
    a.d.arc([cx-3,ty-13,cx+19,ty+19],280,90,fill=OUT,width=5); a.d.arc([cx-2,ty-12,cx+18,ty+18],280,90,fill=RED[2],width=3)
    a.ln([(cx+10,ty-12),(cx+10,ty+18)],WH[1])
    legs(a,cx,52,k,SKIN); torso(a,cx,ty,k+1,SKIN); khố(a,cx,ty,RED,GRN)
    a.ln([(cx-7,ty+2),(cx+6,ty+13)],WOOD[2],2); a.ln([(cx,ty+6),(cx,ty+11)],SKIN[0])
    hy=ty-5
    a.sh([(cx-5,hy-2),(cx+5,hy-2),(cx+6,hy+5),(cx-6,hy+5)],HAIR); face(a,cx,hy)
    a.el([cx-3,hy-9,cx+3,hy-3],HAIR); a.ln([(cx-6,hy-2),(cx+6,hy-2)],RED[2],3); a.ln([(cx+5,hy-2),(cx+10,hy+2)],RED[2],2)
    axe(a,14,[17,14][k],19,46,k)
    a.limb([(cx-8,ty+2),(cx-14,ty+9),(17,ty+9)],5,SKIN); hand(a,17,ty+9)
    if k==0:
        a.limb([(cx+8,ty+2),(cx+13,ty+9),(cx+8,ty+13)],5,SKIN); hand(a,cx+8,ty+13)
    else:   # dan than
        a.ln([(52,40),(59,14)],OUT,6); a.ln([(52,40),(59,14)],WOOD[1],4); a.el([56,8,63,15],BRZ)
        a.el([42,34,60,52],[BRZ[0],BRZ[1],BRZ[2]]); a.el([46,38,56,48],LIT); a.d.ellipse([49,41,53,45],fill=OUT)
        a.ln([(50,44),(59,13)],WH[2])
        a.limb([(cx+8,ty+2),(cx+12,ty+13),(45,ty+19)],5,SKIN); hand(a,45,ty+19)
        for x,y in ((45,18),(52,3),(38,7)):
            a.el([x-2,y+3,x+2,y+6],LIT); a.ln([(x+2,y+4),(x+2,y-3),(x+6,y)],OUT,3); a.ln([(x+2,y+4),(x+2,y-3),(x+6,y)],LIT[2])
    return a
names=[('thuy','Thủy Tinh · Ám + Thủy + Mộc',thuytinh),('llq','Lạc Long Quân · Quang + Thủy + Mộc',llq),('cdt','Chử Đồng Tử · Quang + Thủy + Thổ',cdt),('mat','Mai An Tiêm · Thủy + Thổ + Mộc',mat),('ts','Thạch Sanh · Quang + Hỏa + Mộc',thachsanh)]
exec("F="+open('f.py').read().split("\nF=")[1].replace("'tru ba dot 1.png'","'tru ba dot 2.png'"))
