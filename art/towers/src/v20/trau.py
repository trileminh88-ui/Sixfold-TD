exec(open('d7.py').read().split("sheet([('Ice")[0])
G=['#3e1604','#7a3406','#a85208','#d07c0c','#eea81c','#ffd448']
H_=['#4a3420','#8a6a44','#c8ac7c','#efe0b8','#fffaf0']
HF=['#2a1408','#4a2410','#6a3818','#8a5428']
def horn(a,p,r,far=False):
    a.part(bez(p,r,.4),H_[:4] if far else H_[1:],bias=.16)
    for t in (.14,.28,.42):
        x,y=bz(p,t); x2,y2=bz(p,t+.04); g=math.atan2(y2-y,x2-x)+math.pi/2; w=r*(1-t)
        pl(a,[(x+w*math.cos(g),y+w*math.sin(g)),(x-w*math.cos(g),y-w*math.sin(g))],H_[1])
def leg(a,top,knee,foot,ramp,r=5):
    a.part([cap(*top,*knee,r,3.2),cap(*knee,*foot,3.2,2.6)],ramp,bias=.08)
    a.part([ell(foot[0],foot[1]+1.6,3.6,2.4)],HF,bias=.14); a.px(int(foot[0]),int(foot[1]+3),HF[0])
def tail(a,p): 
    a.part(bez(p,1.8,1),G[1:5],bias=.18); x,y=p[3]; a.part(bez([(x,y),(x+3,y+3),(x+2,y+6),(x,y+9)],3,.5),HF,bias=.18)
def swirl(a,x,y,s=1):   # xoay long nhu tuong dong
    pl(a,[(x-3*s,y+1),(x-2*s,y-2*s),(x+1,y-3*s),(x+3*s,y-1),(x+2*s,y+1),(x,y+1),(x,y-1)],G[5])
def eyeb(a,x,y,mirror=1):
    a.part([ell(x,y,2.8,2.6)],['#ffffff']*2,flat=0,rim=False); a.part([ell(x-.4*mirror,y+.3,1.7,1.9)],['#180c24']*2,flat=0,rim=False); a.px(int(x-1),int(y-1),'#ffffff')
def glint(a,L): spark(a,L,'#ffd13e')
def A():   # dung nghieng, sung luoi liem
    a=Art(); ped2(a,GD[3],RD[3],25)
    horn(a,[(20,24),(30,8),(48,8),(54,18)],3.6,True)
    tail(a,[(52,30),(61,28),(61,36),(59,40)])
    leg(a,(30,40),(31,47),(29,51),G[:4]); leg(a,(48,38),(52,46),(50,51),G[:4])
    a.part([ell(43,35,12.5,11),ell(32,33,11,12.5),cap(32,33,43,35,11,10.5)],G[1:],bias=-.06)
    swirl(a,45,33,2); swirl(a,34,30,1.5)
    leg(a,(36,40),(37,48),(35,53),G[1:]); leg(a,(50,40),(56,47),(54,53),G[1:])
    a.part([cap(28,32,18,33,9,8)],G[1:],bias=.0)
    a.part([ell(21,35,3.4,2,.5)],G[:4],bias=.1)
    a.part([ell(16,33,8.6,8),cap(16,33,11,43,7.4,5)],G[1:],bias=.06)
    a.part([ell(11,45,6.4,4.6,.15)],BR[1:],bias=.22)
    for x in (8,13): a.part([ell(x,45,1.2,1.5)],HF[:2],rim=False)
    pl(a,[(7,48),(11,49),(15,48)],HF[0])
    a.part([ell(27,29,5,2.6,-.45)],G[1:],bias=.2); a.part([ell(27,29,3,1.2,-.45)],PK[1:3],rim=False)
    horn(a,[(17,27),(20,9),(40,4),(51,12)],4.4)
    pl(a,[(11,30),(15,29),(19,31)],OUT); eyeb(a,16,33)
    pl(a,[(8,44),(7,47)],GD[2])
    a.part([ell(28,43,3,3)],GD[1:],bias=.3); a.px(28,44,OUT); pl(a,[(24,35),(27,41)],RD[2]); pl(a,[(25,35),(28,40)],RD[3])
    glint(a,[(6,14),(58,12),(8,56)])
    return a
def B():   # cui dau huc, tia lo ren
    a=Art(); ped2(a,GD[3],RD[3],25)
    tail(a,[(52,22),(62,10),(54,3),(52,8)])
    leg(a,(33,38),(28,45),(24,50),G[:4]); leg(a,(50,30),(57,39),(55,49),G[:4])
    a.part([ell(47,28,11,10.5),ell(34,31,13,13.5),cap(34,31,47,28,12,10)],G[1:],bias=-.06)
    swirl(a,48,27,2); swirl(a,35,26,2)
    leg(a,(41,36),(38,46),(40,53),G[1:]); leg(a,(52,33),(60,43),(58,53),G[1:])
    horn(a,[(24,40),(34,30),(34,18),(24,14)],3.8,True)
    a.part([ell(18,43,10,8.4,.35),cap(20,42,11,50,8,5.4)],G[1:],bias=.06)
    a.part([ell(11,51,6.6,4.4,.3)],BR[1:],bias=.22)
    for x in (8,13): a.part([ell(x,51,1.2,1.5)],HF[:2],rim=False)
    a.part([ell(29,42,4.8,2.4,.25)],G[1:],bias=.2)
    horn(a,[(15,38),(-1,34),(1,18),(13,13)],4.4)
    P=[(12,39),(22,43),(21,46),(13,44)]; a.part([ell(17,43,2.8,2.2)],['#ffffff']*2,flat=0,rim=False)
    a.part([ell(16.6,43.4,1.6,1.8)],[RD[1]]*2,flat=0,rim=False); a.px(16,42,'#ffffff')
    pl(a,[(12,38),(17,40),(22,42)],OUT); pl(a,[(12,37),(17,39),(22,41)],OUT)
    for x,y,r in ((4,56,3),(9,58,2.4),(26,56,2.6)): a.part([ell(x,y,r*1.3,r*.8)],CR[1:],bias=.2)
    for x,y in ((27,8),(37,11),(8,8),(3,44),(45,9)): spark(a,[(x,y)],'#ff7a1c')
    return a
def C():   # nam nghi, ngoanh mat, sung trang khuyet
    a=Art(); ped2(a,GD[3],RD[3],25)
    tail(a,[(52,40),(62,38),(62,46),(57,45)])
    a.part([ell(43,42,14,11),ell(31,44,11,10),cap(31,44,43,42,10,10)],G[1:],bias=-.06)
    swirl(a,46,39,2); swirl(a,50,47,1.5)
    a.part(bez([(52,48),(46,56),(36,54),(34,53)],5,2.8),G[1:],bias=.18); a.part([ell(33,53,3.4,2.6)],HF,bias=.14)
    a.part(bez([(30,47),(33,54),(26,56),(20,54)],4.6,2.8),G[1:],bias=.2); a.part([ell(19,54,3.4,2.6)],HF,bias=.14)
    for d in (-1,1): horn(a,[(23+d*6,23),(23+d*20,24),(23+d*25,8),(23+d*12,3)],4.4)
    for d in (-1,1):
        a.part([ell(23+d*13,31,6,3,d*.3)],G[1:],bias=.14); a.part([ell(23+d*13.6,31,3.6,1.3,d*.3)],PK[1:3],rim=False)
    a.part([ell(23,29,10,8.6),cap(23,30,23,40,9,6.4)],G[1:],bias=.06)
    a.part([ell(23,42,8.6,5.8)],BR[1:],bias=.22)
    for d in (-1,1):
        a.part([ell(23+d*4,41,1.5,1.8)],HF[:2],rim=False)
        eyeb(a,23+d*5,31,d); pl(a,[(23+d*2,28),(23+d*6,26),(23+d*9,28)],OUT)
    pl(a,[(19,45),(23,46),(27,45)],HF[0])
    swirl(a,23,25,1.4)
    pl(a,[(15,47),(23,50),(31,47)],RD[2]); a.part([ell(23,51,2.6,2.6)],GD[1:],bias=.3); a.px(23,52,OUT)
    glint(a,[(5,50),(59,16),(44,10)])
    return a
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28)
W=Image.new('RGB',(600,3*590+6),(34,27,20)); d=ImageDraw.Draw(W)
for i,(fn,name,k) in enumerate([(A,'A · Đứng, sừng lưỡi liềm','A'),(B,'B · Cúi đầu húc, toé lửa','B'),(C,'C · Nằm, sừng trăng khuyết','C')]):
    y=i*590+6; art=fn(); xs=[p[0] for p in art.g]; ys=[p[1] for p in art.g]
    print(k,min(xs),min(ys),max(xs),max(ys))
    art.save('../v20/tr'+k); im=Image.open(f'../v20/tr{k}.png').convert('RGBA')
    d.rectangle((6,y,594,y+536),fill=(63,107,52)); b=im.resize((512,512),0); W.paste(b,(44,y+12),b)
    s=im.resize((60,60),Image.LANCZOS); W.paste(s,(528,y+470),s)
    d.text((300,y+560),name,font=f,fill=(255,211,90),anchor='mm')
W.save('../v20/trau vang.png')
