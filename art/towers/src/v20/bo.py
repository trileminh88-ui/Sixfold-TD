exec(open('../v20/nghe.py').read().split("f=ImageFont")[0])
wood=['#4a2408','#7a4414','#a86c28','#d09848']
DW=['#2a1006','#4e2208','#74380e','#9c5a1e']
GN=['#1e4a14','#3a7a20','#6cb830','#b4e85a']
def bigeye(a,x,y,rx,ry):
    a.part([ell(x,y,rx,ry)],['#180c24']*2,flat=0,rim=False)
    for dx,dy in ((-1,-2),(0,-2),(-1,-1),(0,-1)): a.px(int(x)+dx,int(y)+dy,'#ffffff')
    a.px(int(x)+1,int(y)+2,'#8ac8ff'); a.px(int(x),int(y)+2,'#8ac8ff')
def f1():   # nghe so sinh
    a=Art(); ped2(a,GD[3],RD[3],18)
    for x in (33,43): a.part([cap(x,47,x,52,2.4,2.2)],G[1:4]); a.part([ell(x,53.4,2.4,1.6)],HF[:3])
    a.part(bez([(45,43),(51,42),(51,47),(50,50)],1.1,.8),G[1:5],bias=.1); a.part([ell(50,51,1.8,2.2)],HF,bias=.2)
    a.part([ell(38,45,8.6,7),ell(33,45,7,7),cap(31,45,30,52,4.4,2.4),cap(40,45,40,52,4.4,2.4)],G[1:],bias=.08)
    for x in (30,40):
        a.part([ell(x,52,2.5,1.9)],CM[1:],bias=.14,rim=False); a.part([ell(x-.3,54,3,1.8)],HF,bias=.18)
        pl(a,[(x+3,46),(x+3,49),(x+2,51)],G[2])
    for x,y,rot in ((11,33,.2),(45,32,-.2)):
        a.part([ell(x,y,6.4,3.2,rot)],G[1:],bias=.1); a.part([ell(x,y+.2,4,1.5,rot)],PK[1:3],rim=False)
    for x in (22,34): a.part([ell(x,18.5,2.4,2.8)],CM[1:],bias=.22)
    a.part([ell(28,31,14,13)],G[1:],bias=.16)
    for t in ((26,18),(29,16),(31,19),(28,20)): a.part([ell(t[0],t[1],1.6,2.2)],G[2:],bias=.22,rim=False)
    a.part([ell(28,40,8,4.8)],CM,bias=.18)
    a.part([ell(28,39.4,5.6,2.8)],['#86584c','#a87866','#c89a84','#e0b8a0'],bias=.16,rim=False)
    for x in (25,31): a.px(x,39,HF[0]); a.px(x,40,HF[0])
    for d in (-1,1): bigeye(a,28+d*7,32,3.4,4); cheek(a,int(28+d*11-1),37)
    pl(a,[(26,43),(28,44),(30,43)],HF[0])
    pl(a,[(24,45),(28,46),(32,45)],RD[2]); a.part([ell(28,47.6,2,2)],GD[2:],bias=.3); a.px(28,48,OUT)
    spark(a,[(8,18),(52,20)])
    return a
def adult(a,big,back,c=0):
    s=1 if big else 0
    for x in (31,49-c): a.part([cap(x,42,x,52,3.4,2.8)],G[1:4]); a.part([ell(x,53.6,3.2,2)],HF[:3])
    a.part(bez([(51-c,32),(60-c,31),(59-c,42),(58-c,46)],1.7,1),G[1:5],bias=.1); a.part([ell(58-c,47.5,2.6,3.8)],HF,bias=.18)
    a.part([ell(42-c*.8,37,13+s-c*.4,11+s*.6),ell(32,36,11,11.4+s),cap(28,38,27,52,6.6,3),cap(45-c,38,45-c,52,7,3)],G[1:],bias=.02)
    for x in (27,45-c):
        a.part([cap(x,50,x,53,3,2.9)],CM[1:],bias=.1,rim=False); a.part([ell(x-.4,54.4,3.8,2.2)],HF,bias=.18)
        pl(a,[(x+3,41),(x+5,45),(x+3,49)],G[2])
    a.part([cap(29,33,21,31,9+s,8.6)],G[1:],bias=.06)
    back(a)
    for x,y,rot in ((6,27,-.2),(35,26,.3)):
        a.part([ell(x,y,6,2.8,rot)],G[1:],bias=.08); a.part([ell(x,y+.3,3.6,1.2,rot)],PK[1:3],rim=False)
    for p in ([(15,19),(5,18),(1,11),(5,6)] if big else [(15,20),(9,19),(7,15),(9,11)], [(26,19),(36,18),(40,11),(36,6)] if big else [(26,20),(32,19),(34,15),(32,11)]):
        horn(a,p,4.2 if big else 3)
    a.part([ell(20,29,10.6,11)],G[1:],bias=.14)
    for t in ((19,19),(21,18),(22,21)): a.part([ell(t[0],t[1],1.6,1.9)],G[2:],bias=.2,rim=False)
    a.part([ell(18,39,9.4,6.4)],CM,bias=.14)
    a.part([ell(18,38,7.6,4.6)],['#5a3a34','#86584c','#a87866','#c89a84'],bias=.14,rim=False)
    for d in (-1,1):
        a.part([ell(18+d*3.6,37,1.3,1.6)],HF[:2],flat=0,rim=False)
        bigeye(a,20+d*5.6,29,2.2,2.6 if big else 2.8)
        pl(a,[(int(20+d*3),24 if big else 23),(int(20+d*8),22 if big else 23)],HF[1])
    pl(a,[(15,42),(18,43),(21,42)],HF[0])
    pl(a,[(25,45),(29,48),(33,45)],CM[2]); pl(a,[(25,46),(29,49),(33,46)],CM[1])
    pl(a,[(12,40),(8,45),(11,50),(19,51),(29,43),(33,38)],RD[2]); pl(a,[(12,41),(9,45),(12,49),(19,50),(29,42)],RD[3])
def yoke(a,ramp):   # ach day, nho cao sau gay
    a.part(bez([(30,30),(29,13),(44,13),(45,34)],3,2.8),ramp,bias=.16)
    pl(a,[(44,34),(48,43),(55,45)],CM[2])
def back2(a):       # bo ma xanh tren lung + ach go
    for tip,bend in (((43,7),(45,20)),((50,6),(48,19)),((57,9),(52,19)),((62,16),(55,20)),((62,25),(56,23))):
        a.part(bez([(48,30),bend,bend,tip],2.4,.6),GN[1:],bias=.16)
    a.part([ell(48,29,6,3.6,-.2)],GN[1:],bias=.1); pl(a,[(43,29),(53,27)],RD[2]); pl(a,[(43,30),(53,28)],RD[3])
    yoke(a,DW)
def back3(a):       # tham do vien vang + ach do
    P=[(32,25),(44,26),(47,43),(31,43)]; P_(a,P,RD[2]); edge(a,P)
    pl(a,[(32,26),(44,27)],GD[3]); pl(a,[(32,41),(46,41)],GD[3]); pl(a,[(32,42),(46,42)],GD[3])
    Q=[(39,29),(43,33),(39,38),(35,33)]; P_(a,Q,GD[3]); P_(a,[(39,31),(41,33),(39,36),(37,33)],RD[1])
    for x in range(33,47,4): pl(a,[(x,44),(x,46)],GD[3])
    yoke(a,['#7a1a10','#c03018','#e8541f','#ffb84a'])
def f2():
    a=Art(); ped2(a,GD[3],RD[3],22); adult(a,False,back2)
    spark(a,[(5,56)])
    return a
WD=['#3c1a08','#7a3c10','#b06c24','#dca050','#f4cc80']
def f3():   # xoay 3/4: nguc no, vai u, mong lui ve sau-phai
    a=Art(); ped2(a,GD[3],RD[3],27)
    # cay o phia sau, tay cay vuot cao hon mong
    a.part(bez([(59,48),(57,36),(64,28),(58,9)],2.6,1.8),WD,bias=.16)
    a.part([cap(55,9,61,6,2,1.8)],WD,bias=.24)
    B_=[(49,53),(58,42),(63,47),(61,55)]; P_(a,B_,'#8c98ac'); P_(a,[(52,51),(58,44),(60,47),(55,52)],'#f4f8ff'); edge(a,B_)
    # chan sau + duoi
    a.part([cap(38,40,37,48,4,3)],G[1:4],bias=.0); a.part([ell(37,49.5,3.4,2.2)],HF[:3])
    a.part(bez([(55,24),(63,24),(62,36),(59,40)],1.8,1),G[1:5],bias=.1); a.part([ell(59,42,2.6,3.6)],HF,bias=.18)
    # than do so: mong sau + vai u
    a.part([ell(45,31,13,12.5,-.3),ell(32,30,15,14.5),cap(32,30,45,31,13,12),cap(49,34,54,45,8.4,3.6),cap(54,45,52,52,3.6,3)],G[1:],bias=-.02)
    a.part([ell(52,53,4,2.4)],HF,bias=.18)
    pl(a,[(48,34),(46,40),(50,45),(50,49)],G[2])
    swirl(a,49,27,2)
    # tham do + ach
    P=[(34,17),(48,21),(50,38),(38,40)]; P_(a,P,RD[2]); edge(a,P)
    pl(a,[(34,18),(47,22)],GD[3]); pl(a,[(38,38),(50,36)],GD[3]); pl(a,[(38,39),(50,37)],GD[3])
    Q=[(43,24),(47,29),(43,34),(39,29)]; P_(a,Q,GD[3]); P_(a,[(43,27),(45,29),(43,31),(41,29)],RD[1])
    yk=['#7a1a10','#c03018','#e8541f','#ffb84a']
    a.part(bez([(13,28),(17,9),(36,9),(37,28)],2.6,2.6),yk,bias=.16)
    pl(a,[(38,28),(48,40),(59,47)],CM[2])
    # uc + chan truoc to
    a.part([ell(26,40,14,11),cap(17,39,13,51,7.6,4.2),cap(33,39,37,51,7.6,4.2)],G[1:],bias=.06)
    for fx,d in ((13,1),(37,-1)):
        a.part([cap(fx,49,fx,52,4,3.8)],CM[1:],bias=.12,rim=False); a.part([ell(fx,54,5,2.8)],HF,bias=.18)
        pl(a,[(fx+d*7,42),(fx+d*5,46),(fx+d*5,49)],G[2])
    # dau to, hoi nghieng sang trai
    for x,y,rot in ((6,32,-.3),(39,31,.35)):
        a.part([ell(x,y,6.4,3.2,rot)],G[1:],bias=.08); a.part([ell(x,y+.3,3.8,1.4,rot)],PK[1:3],rim=False)
    for p in ([(15,25),(3,26),(-1,15),(7,6)],[(29,25),(41,25),(47,14),(39,5)]): horn(a,p,4.6)
    for x,y in ((7,6),(39,5)): a.part([ell(x+.5,y+1,2,2.6)],GD[1:],bias=.3)
    a.part([ell(22,32,12,11.6),cap(22,32,20,42,11,9)],G[1:],bias=.14)
    for t in ((21,22),(23,21),(24,24),(20,25)): a.part([ell(t[0],t[1],1.6,2)],G[2:],bias=.2,rim=False)
    a.part([ell(19,43,10.6,6.8,.1)],CM,bias=.14)
    a.part([ell(19,42,8.6,4.8,.1)],['#5a3a34','#86584c','#a87866','#c89a84'],bias=.14,rim=False)
    for x in (15,23): a.part([ell(x,41.5,1.4,1.7)],HF[:2],flat=0,rim=False)
    for x,d in ((16,-1),(28,1)):
        bigeye(a,x,32,2.2,2.6); pl(a,[(x-d*3,27),(x+d*3,25)],HF[1]); pl(a,[(x-d*3,28),(x+d*3,26)],HF[1])
    pl(a,[(15,46),(19,47),(24,46)],HF[0])
    pl(a,[(12,46),(9,51),(14,55),(24,54),(31,46),(35,38)],RD[2]); pl(a,[(12,47),(10,51),(15,54),(23,53),(30,46)],RD[3])
    for x,y,r in ((45,57,2.4),(49,59,1.6),(27,57,1.4)): a.part([ell(x,y,r,r*.8)],BR[:4],bias=.24)
    for x,y in ((51,8),(3,56)): spark(a,[(x,y)],'#ff7a1c')
    return a
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24)
W=Image.new('RGB',(900,470),(34,27,20)); d=ImageDraw.Draw(W)
for k,(fn,name) in enumerate([(f1,'1 · Nghé non'),(f2,'2 · Trâu chở mạ'),(f3,'3 · Trâu cày vàng')]):
    art=fn(); xs=[p[0] for p in art.g]; ys=[p[1] for p in art.g]
    print(k+1,min(xs),min(ys),max(xs),max(ys))
    art.save(f'../v20/bo{k+1}'); im=Image.open(f'../v20/bo{k+1}.png').convert('RGBA')
    x=k*300+6; d.rectangle((x,8,x+287,296),fill=(63,107,52)); b=im.resize((288,288),0); W.paste(b,(x,8),b)
    d.text((x+144,322),name,font=f,fill=(255,211,90),anchor='mm')
d.rectangle((6,348,893,462),fill=(63,107,52))
d.text((450,364),'Cỡ thật',font=f,fill=(243,232,210),anchor='mm')
for k in range(3):
    s=Image.open(f'../v20/bo{k+1}.png').convert('RGBA').resize((64,64),Image.LANCZOS); W.paste(s,(k*300+118,388),s)
W.save('../v20/trau cay.png')
