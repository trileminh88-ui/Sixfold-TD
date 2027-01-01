exec(open('all.py').read().split('# ---- sheet')[0])
def line(a,pts,c):
    for p,q in zip(pts,pts[1:]): a.line(p,q,c)
def ca1():   # nhin ngang, boi sang trai
    a=Art(); ped(a,BL[3],20); a.part([ell(32,53.5,18,3.6)],BL[1:4],rim=False)
    a.part([(l) for l in [cap(42,39,56,28,3,3.4)]],RD[1:],bias=.1); a.part([cap(42,40,56,50,3,3.4)],RD[1:])
    a.poly([(42,39),(57,27),(52,39),(57,51),(42,41)],RD[2]); line(a,[(44,39),(54,31)],RD[3]); line(a,[(44,41),(54,47)],RD[1])
    a.part(bez([(23,30),(28,20),(38,22),(40,31)],3,1.6),BL[1:],bias=.1)
    H=a.part([ell(29,39,16,11)],RD,bias=.1); a.part([ell(26,45,12,5)],CR[1:],rim=False,bias=.1)
    for x,y in [(33,35),(38,34),(35,40),(40,39),(37,45)]: line(a,[(x,y-2),(x+2,y),(x,y+2)],GD[3])
    line(a,[(26,31),(29,35),(29,43),(26,48)],RD[1])
    a.part(bez([(29,44),(34,45),(36,49),(34,52)],3,1),BL[1:],bias=.15)
    eye(a,20,36,4); cheek(a,23,43); a.line((13,42),(17,43),OUT)
    a.part(bez([(15,43),(10,45),(10,49),(13,50)],1,.6),GD[2:])
    for x,y in [(9,30),(7,35)]: a.part([ell(x,y,1.8,1.8)],BL[2:],bias=.2)
    return a
def ca2():   # nhin ngang, nhay qua cong Vu Mon
    a=Art(); ped(a,BL[3],22)
    for x in (9,55): a.part([cap(x,14,x,51,3.4)],ST[1:])
    a.part([cap(6,11,58,11,3)],RD[1:])
    a.part(bez([(6,11),(1,11),(1,8),(2,5)],2,.8),GD[1:]); a.part(bez([(58,11),(63,11),(63,8),(62,5)],2,.8),GD[1:])
    a.part([ell(32,11,5,4.4)],GD,bias=.1)
    for x,y,w in [(19,53,8),(44,53,8)]: a.part([ell(x,y,w,3)],BL[2:])
    # than ca cheo
    a.poly([(44,38),(57,34),(51,43),(55,55),(41,43)],RD[2]); line(a,[(45,39),(55,36)],GD[3]); line(a,[(44,43),(52,51)],GD[2])
    a.part(bez([(21,29),(31,25),(40,30),(46,41)],10,3.4),RD,bias=.12)
    a.part(bez([(19,35),(26,39),(34,40),(42,43)],4.4,1.2),CR[1:],bias=.08)
    a.part(bez([(30,22),(38,17),(44,20),(48,27)],3,.8),RD[1:],bias=.1)
    for x,y in [(29,27),(34,29),(31,33),(38,33),(36,37),(41,38)]: line(a,[(x,y-2),(x+2,y),(x,y+2)],GD[3])
    line(a,[(23,21),(26,26),(25,33),(21,37)],RD[1])
    a.part(bez([(26,35),(27,43),(33,46),(38,45)],3,.8),GD[1:],bias=.1)
    eye(a,18,27,4); a.line((11,32),(15,34),OUT); cheek(a,21,33)
    a.part(bez([(12,33),(6,34),(5,41),(8,44)],1.2,.6),GD[2:])
    for x,y in [(17,46),(24,50),(49,28),(14,42)]: a.part([ell(x,y,1.6,2)],BL[2:],bias=.25)
    return a
def ngua2():
    a=Art(); ped(a,RD[3],21)
    for x,hx,hy in [(41,45,54),(46,50,52)]: a.part([cap(x,41,hx,hy,3.2,2.2)],HS); a.part([ell(hx,hy+1,2.8,2)],GD[2:])
    a.part(bez([(30,42),(21,42),(18,45),(20,50)],3.2,2.2),HS,bias=.1); a.part([ell(20,51,2.8,2)],GD[2:])
    a.part([cap(31,43,30,53,3.4,2.4)],HS,bias=.05); a.part([ell(30,54,2.8,2)],GD[2:])
    a.part(bez([(46,37),(57,33),(52,47),(59,50)],4.4,1),RD[1:],bias=.15); a.part(bez([(46,38),(53,36),(51,45),(55,47)],2,.6),GD[2:],bias=.2)
    a.part([ell(39,40,11,8.6,-.2)],HS,bias=.08)
    a.part(bez([(35,39),(30,35),(28,30),(26,26)],6.4,5),HS,bias=.08)
    for p,r in [([(29,17),(40,14),(36,27),(45,30)],4),([(31,24),(39,26),(37,36),(43,37)],3.2)]:
        a.part(bez(p,r,.8),RD[1:],bias=.18); a.part(bez(p,r*.4,.4),GD[2:],bias=.2)
    a.part([ell(24,24,9.6,9.6)],HS,bias=.14); a.part([ell(17,30,6.6,5,-.4)],CR[1:],bias=.05)
    for x,ex in ((19,16),(29,32)): a.part([cap(x,18,ex,10,2.6,.8)],HS,bias=.1)
    a.part(bez([(23,16),(28,13),(30,17),(28,20)],2.6,1),GD[1:],bias=.1)
    eyes(a,20,30,23,3); a.px(14,31,OUT); a.px(18,32,OUT); cheek(a,30,29); return a
def voi3():
    a=Art(); ped(a,GD[3],25)
    # long vang
    a.part([cap(50,12,50,44,1.2)],BR[1:])
    for x in (18,45): a.part([cap(x,40,x,52,5.4,6)],EL[1:]); a.part([cap(x-4,50,x+4,50,1.8)],GD[1:])
    a.part([ell(36,37,18,13)],EL[1:])
    a.part([ell(40,33,13,9)],RD[1:]); a.part([cap(28,40,52,40,1.6)],GD[2:])
    for x in (31,37,43,49): a.part([ell(x,43,1.4,2.4)],GD[2:],bias=.2)
    a.poly([(36,11),(50,1),(64,11)],RD[2]); a.poly([(50,1),(64,11),(50,11)],RD[1]); a.part([cap(36,12,64,12,2)],GD[1:]); a.part([ell(50,2,2,2)],GD[2:])
    for x in (38,44,50,56,62): a.line((x,14),(x,17),GD[3])
    a.part([ell(21,28,12,12)],EL[1:],bias=.1)
    a.part([ell(35,27,7,11,-.3)],EL[1:]); a.part([ell(35,28,4,7,-.3)],PK[2:],rim=False)
    # voi gio cao
    a.part(bez([(13,30),(4,36),(1,24),(7,14)],5,2.4),EL[1:],bias=.12); a.part([ell(8,12,3,2.4)],EL[1:],bias=.2)
    for i,(x,y,ex,ey) in enumerate([(12,36,2,44),(17,39,10,50),(23,40,21,51)]):
        a.part(bez([(x,y),(x-2,y+7),(ex-3,ey+2),(ex,ey-4)],2.6,.6),GD[1:],bias=.15)
    a.poly([(13,18),(13,9),(18,14),(21,7),(24,14),(29,9),(29,18)],GD[3]); a.part([cap(13,18,29,18,2)],GD); a.part([ell(21,18,2.2,2.2)],RD[2:])
    eyes(a,15,26,27,3); cheek(a,28,33); spark(a,[(4,5),(60,30)]); return a
def ga3():   # ga chin cua, nhin ngang nhu dang 2
    a=Art(); ped(a,GD[2],23)
    for p,r,col in [([(44,36),(46,4),(62,6),(61,24)],4.4,OC),([(46,39),(58,14),(66,30),(60,42)],4,BR),([(45,42),(58,28),(62,44),(53,49)],3.4,OC),([(42,33),(38,6),(50,1),(55,8)],3.2,BR)]:
        a.part(bez(p,r,1),col[1:],bias=.15)
        a.part(bez(p,1.2,.4),GD[2:],bias=.2)
    for x in (25,39):
        a.part([cap(x,44,x,54,2.8)],GD[:4])
        for d in (-6,-1,4): a.line((x,54),(x+d,56),GD[2])
    # cua to, de doc o co nho
    for x,d in ((25,-1),(39,1)):
        for y in (46,51):
            a.poly([(x+d*2,y),(x+d*8,y-2),(x+d*2,y+2)],CR[3])
    a.part([ell(34,39,15,11.4,-.15)],OC,bias=.18)
    a.part(bez([(34,36),(48,32),(50,44),(38,46)],5,1),BR[1:],bias=.15)
    for dy in (0,4): line(a,[(36,37+dy),(43,36+dy),(47,39+dy)],GD[3])
    a.part(bez([(28,40),(22,34),(22,28),(21,22)],8,6.4),OC,bias=.24)
    for x,y,ex,ey in [(23,24,30,38),(20,26,25,41),(26,25,36,35)]: a.part(bez([(x,y),(x+3,y+4),(ex,ey-4),(ex,ey)],2.2,.6),GD[2:],bias=.2)
    for x,y,r in [(18,9,3.4),(23,6,4.4),(29,8,3.8),(32,13,2.6)]: a.part([ell(x,y,r,r+1)],RD[1:],bias=.1)
    a.part([ell(20,20,10,10)],OC,bias=.3)
    a.poly([(12,19),(2,23),(12,27)],'#ff8a1c'); a.line((4,23),(12,23),'#7a3a10'); a.part([ell(13,31,2.6,4.4)],RD[1:])
    eye(a,18,18,4); a.line((13,13),(23,14),BR[0]); cheek(a,22,25)
    spark(a,[(6,46),(58,55)]); return a
for n,f in dict(c1=ca1,c2=ca2,h2=ngua2,v3=voi3,g3=ga3).items(): f().save(n)
s=open('all.py').read(); tail=s[s.index('def load(p):'):]
tail=tail.replace("T+'T3.png'","'h2.png'")
exec(tail)
