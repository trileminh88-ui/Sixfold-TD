exec(open('d6.py').read().split("F='/usr/share")[0])
def bt(k):
    if k==2: return bachtri()
    a=Art(); ped2(a,GD[3],BL[3],[17,21][k])
    if k==0:   # ga con tri trang
        for x in (28,36): a.part([cap(x,49,x,54,1.4)],RD[1:]); pl(a,[(x-3,55),(x+2,55)],RD[3])
        a.part(bez([(40,45),(48,44),(52,38),(50,33)],3,1),WH[1:],bias=.16); a.part(bez([(43,44),(48,41),(50,37),(50,34)],1.2,.5),BL[1:],bias=.3,rim=False)
        a.part([ell(32,43,11.4,9.4)],WH[1:],bias=.18)
        a.part([ell(32,31,11,10)],WH[1:],bias=.26)
        for d in (-1,1):
            a.part(bez([(32+d*10,41),(32+d*16,43),(32+d*15,49),(32+d*8,49)],3.4,1.2),WH[1:],bias=.1)
            a.part([ell(32+d*6,30,4.4,4.4)],RD[1:],bias=.24); eye(a,32+d*6,30,3)
        P_(a,[(29,35),(35,35),(32,40)],GD[3]); edge(a,[(29,35),(35,35),(32,40)])
        for t in ([(32,22),(30,16),(33,13),(37,14)],[(31,22),(26,18),(26,15),(28,13)]): a.part(bez(t,1.6,.6),BL[1:],bias=.3)
        crystal(a,51,22,3)
    else:      # tri nho, duoi vua
        for t,r in (([(40,40),(54,36),(58,46),(55,53)],4),([(39,38),(50,26),(60,30),(59,40)],3.2)):
            a.part(bez(t,r,.8),WH[1:],bias=.16); a.part(bez(t,1,.3),BL[1:],bias=.26,rim=False)
        for x in (29,37):
            a.part([cap(x,45,x,54,1.5,1.3)],RD[1:],bias=.2); pl(a,[(x-4,55),(x+2,55)],RD[3])
        a.part([ell(34,41,11,8.6,.25)],WH[1:],bias=.2)
        a.part(bez([(31,39),(40,34),(46,40),(50,45)],4.4,.8),WH[1:],bias=.08)
        for i in range(3): pl(a,[(34+i*3,40+i),(40+i*3,45+i)],BL[2])
        a.part(bez([(28,39),(21,35),(28,31),(25,27)],5,3.8),WH[1:],bias=.22)
        for t in ([(26,19),(30,11),(36,11),(40,15)],[(27,21),(34,16),(38,19),(43,18)]): a.part(bez(t,1.8,.5),BL[1:],bias=.28)
        a.part([ell(24,25,8.4,8)],WH[1:],bias=.28); a.part([ell(23,25,4.8,4.4)],RD[1:],bias=.24)
        B=[(16,25),(10,28),(9,31),(17,30)]; P_(a,B,GD[3]); edge(a,B); eye(a,22,25,3); cheek(a,25,30)
        crystal(a,8,45,3); crystal(a,54,14,3)
    return a
def va(k):
    if k==2: return vanganh()
    a=Art(); ped2(a,GD[3],MS[3],[17,21][k])
    if k==0:   # chim non trong bong hoa
        for i in range(7):
            t=math.pi*(-.08+i*1.16/6); x=32+15*math.cos(t); y=44+9*math.sin(t)
            a.part([cap(32,47,x,y,5,3.4)],PK[1:],bias=.24)
        a.part([ell(32,35,11.4,10.6)],GOLD,bias=.24)
        for d in (-1,1):
            a.part(bez([(32+d*9,38),(32+d*16,38),(32+d*16,44),(32+d*11,45)],3.2,1),GOLD,bias=.16)
            pl(a,[(32+d*11,30),(32+d*3,32)],BK[1]); pl(a,[(32+d*11,31),(32+d*3,33)],BK[1]); eye(a,32+d*5,33,3); cheek(a,32+d*8-1,39)
        B=[(29,37),(35,37),(32,42)]; P_(a,B,RD[2]); edge(a,B)
        a.part(bez([(32,25),(31,19),(34,17),(38,18)],1.8,.6),GOLD,bias=.3)
        for x in (19,32,45): a.part([ell(x,50,7,3.4)],PK[2:],bias=.22)
        leafb(a,13,52,3.4,2.9); leafb(a,51,52,3.4,.25)
    else:      # tap bay
        a.part(bez([(30,30),(38,16),(48,12),(56,14)],6,1),GOLD,bias=.04)
        for x,y in ((56,14),(52,20),(46,24)): a.part([cap(36,28,x,y,3,1)],BK[1:],bias=.24)
        for t in ([(36,40),(46,44),(50,52),(57,52)],[(35,43),(42,50),(44,54),(50,56)]): a.part(bez(t,3.4,1),BK[1:],bias=.2); a.part(bez(t,1.4,.5),GOLD[2:],bias=.2)
        for x in (25,32): a.part([cap(x,46,x,53,1.4)],BR[1:]); pl(a,[(x-3,54),(x+2,54)],BR[3])
        a.part([ell(30,39,10.6,9,.35)],GOLD,bias=.22)
        a.part(bez([(29,36),(40,32),(48,30),(56,28)],5.6,1),GOLD,bias=.18)
        for x,y in ((56,28),(53,33),(48,37)): a.part([cap(36,37,x,y,2.8,1)],BK[1:],bias=.24)
        a.part([ell(23,28,9,8.4)],GOLD,bias=.28)
        a.part(bez([(15,26),(21,24),(27,23),(34,25)],2.2,.9),BK[1:],bias=.24)
        B=[(15,29),(8,31),(7,33),(16,33)]; P_(a,B,RD[2]); edge(a,B); eye(a,20,27,3); cheek(a,22,32)
        a.part(bez([(25,20),(25,15),(29,13),(33,15)],1.6,.5),GOLD,bias=.25)
        for x,y in ((9,47),(12,12)):
            for i in range(5):
                t=i*2*math.pi/5; a.part([ell(x+3*math.cos(t),y+3*math.sin(t),2.1,2.1)],PK[2:],bias=.3,rim=False)
            a.part([ell(x,y,1.5,1.5)],GD[3:],bias=.3,rim=False)
    return a
def hh(k):
    if k==2: return hacho()
    a=Art(); ped2(a,PU[3],TN[3],[18,22][k])
    def head(hx,hy,s,fierce):
        for d in (-1,1):
            a.part([ell(hx+d*9*s,hy-8*s,4*s,4.2*s)],BK[1:],bias=.24); a.part([ell(hx+d*9*s,hy-8*s,1.8*s,2.2*s)],OR[1:4],rim=False)
            if fierce:
                P=[(hx+d*8*s,hy+1),(hx+d*16*s,hy+5*s),(hx+d*8*s,hy+7*s)]; P_(a,P,BK[2]); edge(a,P)
        a.part([ell(hx,hy,11.6*s,10*s)],BK[1:],bias=.28)
        for y,w in ((-7,3),(-4.6,2.4)): pl(a,[(hx-w,hy+y*s),(hx+w,hy+y*s)],OR[3])
        pl(a,[(hx,hy-8*s),(hx,hy-3*s)],OR[3])
        for d in (-1,1):
            pl(a,[(hx+d*11*s,hy),(hx+d*7*s,hy+1)],OR[3]); pl(a,[(hx+d*10*s,hy+3),(hx+d*7*s,hy+3)],OR[3])
        a.part([ell(hx-3*s,hy+5*s,4.4*s,3.2*s),ell(hx+3*s,hy+5*s,4.4*s,3.2*s)],CR[1:],bias=.2)
        P_(a,[(hx-2,hy+3*s),(hx+2,hy+3*s),(hx,hy+3*s+2)],PK[1])
        if fierce:
            for d in (-1,1):
                E=[(hx+d*2,hy+1),(hx+d*4,hy-2),(hx+d*9*s,hy-3),(hx+d*6,hy+1)]; P_(a,E,GD[3]); edge(a,E); pl(a,[(hx+d*5,hy-1),(hx+d*5,hy)],OUT)
                pl(a,[(hx+d*1,hy-2),(hx+d*9*s,hy-6*s)],CR[4]); pl(a,[(hx+d*1,hy-1),(hx+d*9*s,hy-5*s)],OUT)
            pl(a,[(hx-4,hy+7*s),(hx+4,hy+7*s)],OUT); P_(a,[(hx-3,hy+7*s),(hx-1,hy+7*s),(hx-2,hy+7*s+3)],'#ffffff'); P_(a,[(hx+1,hy+7*s),(hx+3,hy+7*s),(hx+2,hy+7*s+3)],'#ffffff')
        else:
            for d in (-1,1): eye(a,round(hx+d*5*s),round(hy),3); pl(a,[(hx+d*3,hy-5),(hx+d*7,hy-5)],CR[4]); cheek(a,round(hx+d*8*s-1),round(hy+4*s))
            pl(a,[(hx-2,hy+7*s),(hx,hy+7*s-1),(hx+2,hy+7*s)],OUT)
    if k==0:
        t=[(39,50),(54,52),(56,40),(49,37)]
        a.part(bez(t,3.4,2.6),BK[1:],bias=.22)
        for s in (.45,.7,.92):
            x,y=bz(t,s); pl(a,[(x-3,y-1),(x+2,y+1)],OR[3])
        a.part([ell(32,45,9.6,9)],BK[1:],bias=.2); a.part([ell(32,47,5,6)],CR[1:],rim=False,bias=.18)
        for x in (25,39): a.part([ell(x,50,5,4.4)],BK[1:],bias=.16); pl(a,[(x-3,48),(x,49)],OR[3]); a.part([ell(x,54,3.8,2)],BK[1:],bias=.32)
        for x in (29,35): a.part([cap(x,45,x,53,2.6,2.8)],BK[1:],bias=.28); a.part([ell(x,54,3,1.8)],BK[1:],bias=.36); a.px(x,55,CR[4])
        head(32,32,1.0,False)
        a.part(bez([(49,21),(52,24),(49,28),(52,30)],1.8,.4),PU[2:],bias=.3)
    else:
        t=[(48,36),(62,34),(60,14),(48,15)]
        a.part(bez(t,3.6,2.4),BK[1:],bias=.22)
        for s in (.35,.6,.85):
            x,y=bz(t,s); x2,y2=bz(t,s+.03); g=math.atan2(y2-y,x2-x)+math.pi/2
            pl(a,[(x+3*math.cos(g),y+3*math.sin(g)),(x-3*math.cos(g),y-3*math.sin(g))],OR[3])
        for x,fx in ((43,42),(32,30)): a.part([cap(x,42,fx,53,3.6,2.6)],BK[:4]); a.part([ell(fx-1,54,3.2,1.8)],BK[:4])
        body=a.part([ell(41,40,12,9),ell(31,40,9,9)],BK[1:],bias=.2)
        for x0,y0,w in ((36,30,2),(42,30,2.2),(48,33,2)):
            clip(a,body,lambda:(P_(a,[(x0-w,y0),(x0+w,y0),(x0-2,y0+11)],OR[2]),pl(a,[(x0-w,y0),(x0-2,y0+11)],OR[4])))
        a.part(bez([(46,43),(53,47),(50,51),(47,53)],4.6,2.8),BK[1:],bias=.24); a.part([ell(46,54,4,2.2)],BK[1:],bias=.32)
        a.part([cap(28,42,22,53,4.6,3)],BK[1:],bias=.28); a.part([ell(20,54,4.4,2.4)],BK[1:],bias=.34)
        for fx in (20,46):
            for d in (-3,0,3): a.px(fx+d,55,CR[4])
        head(22,30,.94,True)
        a.part(bez([(7,50),(3,46),(9,44),(7,39)],2.6,.4),PU[2:],bias=.3)
        spark(a,[(52,50),(38,14)],'#ffa824')
    return a
def sheet(ROWS,out):
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24)
    W=Image.new('RGB',(900,len(ROWS)*298+40),(34,27,20)); d=ImageDraw.Draw(W)
    for i,h in enumerate(['Dạng 1','Dạng 2','Dạng 3','Cỡ thật']): d.text(([130,400,670,848][i],20),h,font=f,fill=(243,232,210),anchor='mm')
    for r,(n,fn,key) in enumerate(ROWS):
        y=40+r*298; d.text((8,y+16),n,font=f,fill=(255,211,90),anchor='lm')
        d.rectangle((798,y+34,897,y+294),fill=(63,107,52))
        for k in range(3):
            art=fn(k); xs=[p[0] for p in art.g]; ys=[p[1] for p in art.g]
            if k<2 and (min(xs)<1 or min(ys)<1 or max(xs)>62): print('CLIP',key,k+1,min(xs),min(ys),max(xs))
            art.save(f'{key}{k+1}'); im=Image.open(f'{key}{k+1}.png').convert('RGBA'); x=k*264
            d.rectangle((x+3,y+34,x+263,y+294),fill=(63,107,52)); b=im.resize((256,256),0); W.paste(b,(x+5,y+36),b)
            s=im.resize((60,60),Image.LANCZOS); W.paste(s,(818,y+50+k*80),s)
    W.save(out)
sheet([('Ice · Bạch Trĩ (Quang + Thủy)',bt,'bt'),('Life · Vàng Anh (Quang + Mộc)',va,'va'),('Gunpowder · Hắc Hổ (Ám + Thổ)',hh,'hh')],'tich co nhom 1.png')
