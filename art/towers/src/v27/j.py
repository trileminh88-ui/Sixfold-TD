import math
exec(open('i.py').read().split("names=[('tao'")[0])
NAU=R('#241014','#54242c','#8a4650'); TIM=R('#200c34','#4c2478','#8450b8'); POI=R('#0e4a14','#3cb028','#c4ff70')
COCO=R('#2e1406','#6c3814','#b06c2c'); GHOST=R('#140c2c','#2c2458','#5a50a0'); WISP=R('#0a6a6c','#30d8c0','#d8fff4')
def puff(a,pts,m=POI):
    for x,y,r in pts: a.el([x-r,y-r,x+r,y+r],m)
    for x,y,r in pts: a.d.ellipse([x-r+1,y-r+1,x+r-2,y+r-2],fill=m[1]); a.d.ellipse([x-r+2,y-r+2,x,y],fill=m[2])
# ---- Mu di ghe: khan mo qua, noi thuoc
KHAN=R('#050308','#1c1620','#46384e'); TU=R('#341c08','#74461c','#b47c3c'); YEM=R('#6c0c30','#d42c5c','#ff8ca8')
FAIR=R('#a85c40','#eaa87c','#ffd4ac'); VAY=R('#0c0810','#2c2236','#54446c')
def dighe(k):
    a=A(); a.ped('DFN',[22,27][k])
    cx=22; ty=[27,26][k]
    # vay dup xoe hinh chuong, lien mot khoi
    a.sh([(cx-3,ty+10),(cx+3,ty+10),(cx+7,ty+15),(cx+11,53),(cx+6,55),(cx-6,55),(cx-11,53),(cx-7,ty+15)],VAY,hi=[(cx-4,ty+13),(cx-2,ty+13),(cx-5,52),(cx-8,52)])
    for x in (-3,2,6): a.ln([(cx+x//2,ty+16),(cx+x,53)],VAY[0])
    # vai xuoi, eo thon
    a.sh([(cx-6,ty+2),(cx-3,ty),(cx+3,ty),(cx+6,ty+2),(cx+4,ty+7),(cx+2,ty+10),(cx+4,ty+13),(cx-4,ty+13),(cx-2,ty+10),(cx-4,ty+7)],TU)
    a.sh([(cx-2,ty),(cx+2,ty),(cx+4,ty+6),(cx,ty+10),(cx-4,ty+6)],YEM,hi=[(cx-1,ty+2),(cx,ty+2),(cx-2,ty+6)])
    # ta ao mong, roi sau hai ben
    for s_ in (-1,1): a.sh([(cx+s_*3,ty+12),(cx+s_*6,ty+13),(cx+s_*11,48),(cx+s_*8,49)],TU)
    a.ln([(cx-4,ty+11),(cx+4,ty+11)],POI[1],2); a.ln([(cx-1,ty+12),(cx-3,ty+23)],POI[1],2); a.ln([(cx+1,ty+12),(cx+2,ty+21)],YEM[2],2)
    hy=ty-6
    # co thon
    a.d.rectangle([cx-2,hy+5,cx+1,ty],fill=FAIR[1])
    # bui toc sau gay
    a.el([cx-11,hy,cx-4,hy+7],KHAN)
    # mat trai xoan
    a.sh([(cx-5,hy-3),(cx+5,hy-3),(cx+5,hy+1),(cx+3,hy+4),(cx,hy+7),(cx-3,hy+4),(cx-5,hy+1)],FAIR)
    # khan mo qua om dau, khong nut duoi cam
    a.sh([(cx-7,hy+1),(cx-6,hy-5),(cx-3,hy-8),(cx+3,hy-8),(cx+6,hy-5),(cx+7,hy+1),(cx+5,hy),(cx+3,hy-4),(cx+1,hy-3),(cx,hy-1),(cx-1,hy-3),(cx-3,hy-4),(cx-5,hy)],KHAN,hi=[(cx-5,hy-3),(cx-3,hy-6),(cx,hy-7),(cx-2,hy-5),(cx-4,hy-2)])
    # duoi ga
    a.ln([(cx+6,hy+1),(cx+9,hy+6),(cx+8,hy+11)],OUT,4); a.ln([(cx+6,hy+1),(cx+9,hy+6),(cx+8,hy+11)],KHAN[1],2)
    # long may cong, mi dai, moi do, ma hong
    for s_ in (-1,1):
        a.px(cx+s_*3,hy-1,KHAN[0]); a.px(cx+s_*2,hy,KHAN[0])
        a.px(cx+s_*2,hy+2,OUT); a.px(cx+s_*3,hy+2,OUT); a.px(cx+s_*4,hy+1,OUT); a.px(cx+s_*3,hy+4,YEM[2])
        a.d.rectangle([cx+s_*5,hy+3,cx+s_*5+1,hy+4],fill=GOLD[2])
    a.ln([(cx-1,hy+5),(cx+1,hy+5)],RED[2])
    px_,py=[38,35][k],[40,37][k]; w,h=[19,26][k],[13,16][k]
    line(a,[(px_+w//2+2,py+2),(px_+5,py-11)],WOOD[2],2)
    a.limb([(cx+5,ty+2),(cx+10,ty+7),(px_+5,py-9)],3,TU); hand(a,px_+6,py-9,FAIR)
    pot(a,px_,py,w,h,k)
    a.d.ellipse([px_+1,py-2,px_+w-1,py+1],fill=POI[2])
    if k==0:
        puff(a,[(49,32,3),(54,26,4),(51,18,3)])
        a.limb([(cx-5,ty+2),(cx-12,ty+7),(cx-5,ty+11)],3,TU); hand(a,cx-5,ty+11,FAIR)
    else:
        puff(a,[(52,29,4),(57,20,5),(50,13,7),(41,7,5)])
        for s_ in (-1,1): a.d.ellipse([50+s_*3-2,11,50+s_*3+1,14],fill=OUT)
        a.ln([(47,17),(49,16),(51,17),(53,16)],OUT)
        a.limb([(cx-5,ty+2),(cx-12,ty+2),(cx-14,ty-8)],3,TU); hand(a,cx-14,ty-9,FAIR)
        a.el([cx-18,ty-16,cx-10,ty-10],RED); a.el([cx-16,ty-14,cx-12,ty-11],R('#0e4a14','#3cb028','#c4ff70'))
        spark(a,[(5,36),(60,40),(30,8)],POI[2])
    return a
def flute(a,x0,y0,x1,y1):
    line(a,[(x0,y0),(x1,y1)],BAM[2],2)
    for t in (.4,.6,.8): a.px(int(x0+(x1-x0)*t),int(y0+(y1-y0)*t),OUT)
def notes(a,pts,m=LIT):
    for x,y in pts:
        a.el([x-2,y+3,x+2,y+6],m); line(a,[(x+2,y+4),(x+2,y-3),(x+6,y)],m[2])
def coconut(a,x,y,r,face_=True):
    a.el([x-r,y-r,x+r,y+r],COCO); a.d.ellipse([x-r+3,y-r+3,x-1,y-2],fill=COCO[2])
    for dx,dy in ((-r//2,r//2),(0,r-4),(r//2,r//3),(r//3,-r//2)): a.ln([(x+dx,y+dy),(x+dx+2,y+dy+2)],COCO[0])
    if face_:
        for s in (-1,1):
            a.d.ellipse([x+s*6-3,y-3,x+s*6+2,y+2],fill=WH[2],outline=OUT); a.d.rectangle([x+s*6-1,y-1,x+s*6,y],fill=OUT)
        a.sh([(x-3,y+6),(x+4,y+6),(x+1,y+9),(x,y+9)],R('#3a0c0c','#8a2420','#c05048'))
def spl(a,x,y): a.sh([(x,y+4),(x+3,y-2),(x+7,y+1),(x+10,y+4)],WAT); a.ln([(x+3,y-1),(x+6,y+1)],WH[2])
# ---- So Dua: so dua thoi sao, roi hoa chang trai
def sodua(k):
    a=A(); a.ped('WFN',[22,27][k])
    if k==0:
        coconut(a,30,36,18)
        leaves(a,[(26,17),(34,17),(30,14)],4)
        flute(a,31,44,60,34)
        notes(a,[(50,14),(8,16),(54,40)])
        spl(a,3,51); spl(a,51,51)
    else:
        # vo dua tach doi
        for s in (-1,1):
            pts=[(32+s*8,57),(32+s*24,52),(32+s*30,38),(32+s*22,28),(32+s*18,40),(32+s*10,46)]
            a.sh(pts,COCO); a.ln([(32+s*22,29),(32+s*18,40),(32+s*10,46)],WH[2],2)
        cx=29; ty=23
        legs(a,cx,52,0,SKIN); robe(a,cx,ty,GRN,WH[2])
        hy=ty-5
        hair(a,cx,hy); face(a,cx,hy); topknot(a,cx,hy); a.ln([(cx-5,hy-3),(cx+5,hy-3)],RED[2],3)
        flute(a,cx-1,hy+5,57,hy-1)
        a.limb([(cx+7,ty+2),(cx+14,ty+5),(cx+15,hy+5)],4,GRN); hand(a,cx+15,hy+4)
        a.limb([(cx-7,ty+2),(cx-2,ty+11),(cx+6,hy+7)],4,GRN); hand(a,cx+7,hy+6)
        a.sh([(cx-8,53),(cx+8,53),(cx+6,56),(cx-6,56)],COCO)
        notes(a,[(47,6),(8,10),(54,28)]); spl(a,6,53); spl(a,48,53)
        spark(a,[(20,4),(4,26),(60,16)],LIT[2])
    return a
def wisp(a,x,y,r,h):
    a.sh([(x-r,y),(x-r+1,y-r),(x-1,y-h),(x+1,y-r-1),(x+r,y-r+1),(x+r,y),(x+r-2,y+r),(x-r+2,y+r)],WISP)
    a.d.ellipse([x-r+2,y-r+2,x+r-2,y+r-2],fill=WISP[2])
# ---- Ma Troi: bong ma, lua xanh tren dam
def matroi(k):
    a=A(); a.ped('DWF',[22,27][k])
    cx=32; ty=[24,21][k]
    a.sh([(cx-8,ty),(cx+8,ty),(cx+12,ty+14),(cx+9,ty+24),(cx+5,ty+19),(cx+2,ty+27),(cx-2,ty+20),(cx-6,ty+26),(cx-8,ty+19),(cx-12,ty+23),(cx-12,ty+13)],GHOST,hi=[(cx-7,ty+2),(cx-4,ty+2),(cx-9,ty+18),(cx-11,ty+18)])
    hy=ty-5
    a.sh([(cx,hy-12),(cx+7,hy-6),(cx+9,hy+6),(cx,hy+10),(cx-9,hy+6),(cx-7,hy-6)],GHOST,hi=[(cx,hy-10),(cx-6,hy-5),(cx-8,hy+4),(cx-5,hy-3)])
    a.d.ellipse([cx-5,hy-4,cx+5,hy+7],fill=OUT)
    for s in (-1,1): a.sh([(cx+s*4,hy-1),(cx+s*1,hy+1),(cx+s*3,hy+3)],WISP); a.px(cx+s*2,hy+1,WISP[2])
    for s in (-1,1):
        ex,ey=cx+s*17,ty+[6,0][k]
        a.limb([(cx+s*7,ty+3),(cx+s*13,ty+9),(ex,ey+2)],5,GHOST)
        for dx in (-2,0,2): line(a,[(ex,ey),(ex+dx+s,ey-4)],WH[1])
    wisp(a,cx-18,ty-2,5,13); wisp(a,cx+18,ty+[0,-6][k],5,13)
    if k:
        wisp(a,cx-22,ty+20,4,9); wisp(a,cx+23,ty+17,4,9); wisp(a,cx,6,4,6)
        wisp(a,cx-12,8,3,8); wisp(a,cx+13,7,3,8)
    a.sh([(5,56),(12,52),(22,55),(32,52),(43,55),(52,52),(59,56),(50,58),(14,58)],WAT)
    for x in (10,29,47): a.ln([(x,55),(x+6,55)],WISP[1])
    for x in ((8,55) if k else (10,)): line(a,[(x,54),(x-1,44)],POI[1]); a.el([x-3,40,x,46],COCO)
    if k: spark(a,[(4,14),(61,20),(46,42)],WISP[2])
    return a
names=[('dg','Mụ Dì Ghẻ · Ám + Hỏa + Mộc',dighe),('sd','Sọ Dừa · Thủy + Hỏa + Mộc',sodua),('mt','Ma Trơi · Ám + Thủy + Hỏa',matroi)]
src=("F="+open('f.py').read().split("\nF=")[1]).replace("'tru ba dot 1.png'","'tru ba dot 4.png'").replace("5*350+150","3*350+150").replace("y=1750","y=1050").replace("14+(i*2+k)*74","14+(i*2+k)*90")
exec(src)
