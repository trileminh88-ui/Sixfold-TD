exec(open('d7.py').read().split("sheet([('Ice")[0])
d5=open('d5.py').read()
exec("def bachxa"+d5.split("def bachxa")[1].split("def phuong")[0])
def waves(a,L):
    for x,y,r in L:
        a.part([ell(x,y,r*1.4,r*.55)],BL[1:],bias=.1)
        a.part(bez([(x-r,y),(x-r*.4,y-r*1.1),(x+r*.7,y-r*.9),(x+r*.4,y-r*.25)],r*.42,.7),BL[1:],bias=.22)
        pl(a,[(x-r*.7,y-r*.5),(x-r*.1,y-r*.85),(x+r*.4,y-r*.75)],'#ffffff')
def fin(a,P):
    P_(a,P,FL[2]); pl(a,[P[0],P[1]],FL[4]); edge(a,P)
def nt(k):
    if k==2: return ngutinh()
    a=Art(); ped2(a,BL[3],RD[3],[18,22][k])
    if k==0:   # ca con dau to, rang nhon ti hon
        fin(a,[(41,36),(54,22),(52,34),(60,33),(50,43)])
        a.part(bez([(36,44),(50,52),(56,42),(52,36)],6,2.6),SEA[1:],bias=.16)
        for P in ([(26,25),(31,14),(34,25)],[(33,26),(43,18),(40,30)]): fin(a,P)
        a.part([ell(29,38,13,12)],SEA[1:],bias=.24)
        a.part([ell(29,45,8,4.6)],CR[1:],rim=False,bias=.18)
        for d in (-1,1):
            eye(a,29+d*6-1,34,3); cheek(a,29+d*10-1,40)
            a.part(bez([(29+d*11,42),(29+d*17,42),(29+d*19,37),(29+d*17,34)],1.2,.4),GD[2:],bias=.24)
        pl(a,[(25,43),(29,45),(33,43)],OUT)
        for x in (26,31): P_(a,[(x,44),(x+2,44),(x+1,47)],'#ffffff')
        waves(a,((19,54,4),(31,55,4.4),(43,54,4)))
        drop(a,8,26,2.4,BL[1:]); drop(a,54,14,2,BL[1:])
    else:      # than dai, ngang cao dau
        fin(a,[(46,32),(52,14),(54,27),(62,22),(59,33),(63,39),(52,42)])
        t=[(34,44),(56,60),(64,34),(50,30)]
        for s in (.4,.55,.7):
            x,y=bz(t,s); fin(a,[(x+2,y-6),(x+6,y-9),(x+5,y+1)])
        H=a.part(bez(t,7.6,2.6),SEA[1:],bias=.14)
        for i in range(3,13):
            x,y=bz(t,i/14); clip(a,H,lambda:pl(a,[(x-1,y-2),(x+1,y),(x-1,y+2)],SEA[1]))
        neck=[(36,49),(42,38),(34,32),(26,31)]
        for s in (.35,.6):
            x,y=bz(neck,s); fin(a,[(x+3,y-7),(x+13,y-9),(x+7,y+1)])
        a.part(bez(neck,7.4,8),SEA[1:],bias=.18)
        for i in range(4):
            x,y=bz(neck,.1+i*.16); a.part([ell(x-5,y+3,3.2,2,-.5)],CR[1:],bias=.16)
        P_(a,[(12,35),(30,33),(32,41),(16,44)],RD[0]); a.part([ell(23,40,4,2.6)],FL[1:],bias=.24,rim=False)
        a.part(bez([(31,41),(26,47),(19,47),(14,45)],4.6,2.4),SEA[1:],bias=.16)
        for x in (18,24): P_(a,[(x-1,43),(x+1,39),(x+3,43)],CR[4]); pl(a,[(x-1,43),(x+1,39),(x+3,43)],OUT)
        for P in ([(28,21),(40,12),(35,25)],[(23,20),(29,10),(30,21)]): fin(a,P)
        a.part(bez([(30,28),(24,23),(17,27),(12,30)],9,4.6),SEA[1:],bias=.24)
        pl(a,[(10,33),(18,34),(29,34)],OUT)
        for x in (13,19,25): P_(a,[(x-1,34),(x+3,34),(x+1,38)],'#ffffff'); pl(a,[(x-1,34),(x+1,38),(x+3,34)],OUT)
        eyeg(a,23,25,3,GD[2:]); pl(a,[(17,21),(22,19),(28,20)],OUT); pl(a,[(17,20),(22,18),(28,19)],SEA[4])
        for p in ([(13,34),(6,38),(6,45),(11,46)],[(28,44),(30,50),(24,52),(21,49)]): a.part(bez(p,1.2,.4),GD[2:],bias=.24)
        waves(a,((12,55,5),(27,56,4.6),(45,55,5.4)))
        puff(a,10,12,3); drop(a,6,26,2,BL[1:])
    return a
def bx(k):
    if k==2: return bachxa()
    a=Art(); ped2(a,BL[3],MS[3],[18,22][k])
    def scales(L):
        for x,y in L: a.line((x-1,y-1),(x+1,y+1),JADE[3]); a.line((x+1,y+1),(x+3,y-1),JADE[3])
    if k==0:   # ran con cuon trong gau nuoc go
        a.part([ell(32,38,13,3.6)],BR[:3],bias=.05)
        a.part(bez([(44,40),(54,34),(50,26),(45,29)],3.4,1),WH[1:],bias=.14)
        a.part([ell(32,37,10,4.4)],WH[1:],bias=.14)
        a.part(bez([(34,38),(40,30),(34,28),(30,26)],5,4.6),WH[1:],bias=.2)
        P_(a,[(19,38),(45,38),(42,53),(22,53)],BR[2])
        for x in (25,32,39): pl(a,[(x,39),(x,52)],BR[0])
        for y in (42,49): pl(a,[(20,y),(44,y)],ST[3]); pl(a,[(20,y+1),(44,y+1)],ST[1])
        edge(a,[(19,38),(45,38),(42,53),(22,53)])
        a.part([ell(30,23,10,8.6)],WH[1:],bias=.28)
        for d in (-1,1):
            eye(a,30+d*5-1,22,3); cheek(a,30+d*8-1,27)
        pl(a,[(28,28),(30,29),(32,28)],OUT); pl(a,[(30,30),(30,33)],RD[3]); pl(a,[(30,33),(28,35)],RD[3]); pl(a,[(30,33),(32,35)],RD[3])
        for d in (-1,1): a.part([ell(30+d*5,13,2.6,3,d*.4)],JADE[2:],bias=.3)
        for x,y in ((10,44),(54,14)): a.part([ell(x,y,2.4,2.4)],JADE[2:],bias=.34); spark(a,[(x,y)],'#8ce8b8')
    else:      # vuon co khoi gieng da
        a.part([ell(32,37,16,4.2)],ST,bias=.1); a.part([ell(32,37,12,2.8)],DG[:3],rim=False)
        a.part(bez([(28,39),(20,30),(42,30),(31,21)],4.8,4),WH[1:],bias=.2)
        scales(((28,34),(32,30),(31,25)))
        a.part([ell(27,18,9,7.4),ell(21,21,5.4,4)],WH[1:],bias=.28)
        for d in ([(30,12),(35,6),(40,8),(41,13)],[(33,15),(38,13),(41,16),(42,20)]): a.part(bez(d,1.8,.5),JADE[1:],bias=.24)
        eyeg(a,24,16,3,RD[2:]); pl(a,[(17,23),(24,24),(27,23)],OUT); a.px(19,24,'#ffffff')
        pl(a,[(16,21),(11,23),(8,22)],RD[3]); pl(a,[(11,23),(9,26)],RD[3])
        W_=[(17,38),(47,38),(46,52),(18,52)]; P_(a,W_,ST[2])
        for y in (43,48): pl(a,[(18,y),(46,y)],ST[0])
        for x,y0 in ((24,38),(36,38),(30,43),(42,43),(24,48),(36,48)): pl(a,[(x,y0),(x,y0+5)],ST[0])
        for x,y0 in ((19,39),(31,39),(25,44),(37,44)): pl(a,[(x,y0),(x+4,y0)],ST[4])
        pl(a,[(19,51),(24,49),(27,51)],MS[2]); edge(a,W_)
        a.part(bez([(40,36),(54,32),(56,48),(50,48)],3.4,1),WH[1:],bias=.18)
        scales(((48,37),(51,41)))
        for x,y in ((9,42),(54,16)): a.part([ell(x,y,2.4,2.4)],JADE[2:],bias=.34); spark(a,[(x,y)],'#8ce8b8')
    return a
def tv(k):
    if k==2: return trauvang()
    a=Art(); ped2(a,GD[3],RD[3],[18,22][k])
    if k==0:   # nghe con ngoi, sung moi nhu
        a.part(bez([(40,46),(52,46),(54,38),(50,36)],1.6,1),GOLD,bias=.2); a.part([ell(50,35,2.4,3.2)],BR[1:],bias=.16)
        a.part([ell(33,45,11,9)],GOLD,bias=.14)
        for x in (22,43): a.part([ell(x,50,5.4,4.4)],GOLD,bias=.1); a.part([ell(x,54,3.6,2)],BR[1:],bias=.16)
        for x in (28,37): a.part([cap(x,45,x,53,3,2.8)],GOLD,bias=.22); a.part([ell(x,54,3.2,1.8)],BR[1:],bias=.16)
        for d in (-1,1):
            a.part(bez([(32+d*7,23),(32+d*10,22),(32+d*12,19),(32+d*11,16)],2.4,1),CR[1:],bias=.2)
            a.part([ell(32+d*15,30,5.4,3,d*.45)],GOLD,bias=.14); a.part([ell(32+d*15,30,2.8,1.4,d*.45)],PK[1:],rim=False,bias=.2)
        a.part([ell(32,31,12,11)],GOLD,bias=.28)
        a.part([ell(32,38,8.6,5.4)],CR[1:],bias=.14)
        for d in (-1,1):
            a.part([ell(32+d*3.6,37,1.4,1.8)],BR[:3],rim=False); eye(a,32+d*6-1,28,3); cheek(a,32+d*10-1,33)
        pl(a,[(30,41),(32,42),(34,41)],OUT)
        pl(a,[(25,43),(32,46),(39,43)],RD[3]); a.part([ell(32,48,2.6,2.6)],GD[2:],bias=.3); a.px(32,49,OUT)
        spark(a,[(9,16),(55,20),(12,44)])
    else:      # trau to, sung ngan cong
        a.part(bez([(47,35),(59,35),(57,46),(59,49)],1.7,1),GOLD,bias=.2); a.part([ell(58,50,2.4,3.6)],BR[1:],bias=.16)
        for x,fx in ((45,47),(35,36)): a.part([cap(x,43,fx,52,4.4,3.2)],GOLD,bias=.02); a.part([ell(fx,54,3.4,2)],BR[1:],bias=.1)
        a.part([ell(38,40,13,10,.05)],GOLD,bias=.14)
        for x,fx in ((41,41),(27,25)): a.part([cap(x,45,fx,52,4.4,3.4)],GOLD,bias=.2); a.part([ell(fx,54,3.6,2)],BR[1:],bias=.16)
        P=[(33,32),(43,32),(40,39),(36,42),(33,38)]; a.poly(P,RD[2]); a.line((33,32),(43,32),GD[3])
        for x,y in ((47,38),(49,43)): a.line((x-2,y),(x,y-2),GOLD[4]); a.line((x,y-2),(x+2,y),GOLD[4])
        for d in (-1,1):
            a.part(bez([(23+d*7,24),(23+d*17,23),(23+d*17,16),(23+d*12,13)],3,.6),CR[1:],bias=.18)
            a.part([ell(23+d*13,32,4.6,2.6,d*.4)],GOLD,bias=.14)
        a.part([ell(23,31,10,10)],GOLD,bias=.28)
        a.part([ell(21,39,8.6,5.6)],CR[1:],bias=.14)
        for d in (-1,1): a.part([ell(21+d*4,38,1.4,1.8)],BR[:3],rim=False); eye(a,23+d*5-1,29,3)
        a.part([cap(23,22,23,25,1.4)],RD[2:],bias=.3)
        pl(a,[(18,45),(23,47),(28,45)],RD[3]); a.part([ell(23,48,2,2)],GD[2:],bias=.3)
        a.part([ell(8,52,3.6,2.4)],BL[2:],bias=.3)
        spark(a,[(7,14),(53,18),(38,12)])
    return a
sheet([('Vapor · Ngư Tinh (Thủy + Hỏa)',nt,'nt'),('Well · Bạch Xà giếng Việt (Thủy + Mộc)',bx,'bx'),('Blacksmith · Trâu Vàng (Hỏa + Thổ)',tv,'tv')],'tich co nhom 2.png')
