exec(open('../v20/trau.py').read().split("def A():")[0])
G=['#4a1e0a','#8a4408','#bc6c0a','#e29412','#f8bc28','#ffda55']
CM=['#a8834a','#d8b878','#f4e0a8','#fff4cc']
def calf(a,head_dy=0,chew=False):
    # chan xa
    for x,y in ((29,44),(47,44)):
        a.part([cap(x,y,x,52,3,2.6)],G[1:4]); a.part([ell(x,53.6,3,2)],HF[:3])
    a.part(bez([(49,36),(57,36),(56,44),(56,48)],1.5,.9),G[1:5],bias=.1); a.part([ell(56,49,2.4,3.4)],HF,bias=.18)
    a.part([ell(40,40,12.5,9.6),ell(32,40,9.6,9.4)],G[1:],bias=.02)
    for x,y in ((24,45),(43,45)):   # chan gan, tat sang mau
        a.part([cap(x,y,x,52,3.8,2.8)],G[1:],bias=.12); a.part([cap(x,50,x,53,2.8,2.7)],CM[1:],bias=.1); a.part([ell(x-.4,54.4,3.6,2.1)],HF,bias=.18)
    # dau
    h=head_dy
    a.part([cap(29,36,23,30+h,7,8)],G[1:],bias=.04)
    for x,y,rot in ((9,25,-.25),(35,24,.35)):
        a.part([ell(x,y+h,6.2,3.1,rot)],G[1:],bias=.1); a.part([ell(x,y+h+.3,3.8,1.4,rot)],PK[1:3],rim=False)
    for p in ([(16,18),(13,16),(11,14),(13,10)],[(28,18),(31,16),(33,14),(31,10)]):
        a.part(bez([(x,y+h) for x,y in p],2.5,.7),H_[1:],bias=.2)
    a.part([ell(22,28+h,11.4,11)],G[1:],bias=.14)
    for t in ((20,18),(22,16),(23,19),(25,17),(21,20),(24,20)): a.part([ell(t[0],t[1]+h,1.8,2)],G[2:],bias=.2,rim=False)
    a.part([ell(20,36+h,9.4,6.2)],CM,bias=.14)
    a.part([ell(20,35+h,7.4,4.4)],['#5a3a34','#86584c','#a87866','#c89a84'],bias=.14,rim=False)
    for d in (-1,1):
        a.part([ell(20+d*3.4,34+h,1.3,1.6)],HF[:2],flat=0,rim=False)
        x=22+d*5.6; y=27+h
        a.part([ell(x,y,2.6,3.2)],['#180c24']*2,flat=0,rim=False); a.px(int(x-1),int(y-2),'#ffffff'); a.px(int(x),int(y-2),'#ffffff'); a.px(int(x-1),int(y-1),'#ffffff'); a.px(int(x+1),int(y+1),'#8ac8ff')
        cheek(a,int(22+d*9-1),31+h)
    pl(a,[(17,39+h),(20,40+h),(23,39+h)],HF[0])
    # yem sang duoi co (dac trung trau Viet)
    pl(a,[(25,43),(29,46),(33,43)],CM[2]); pl(a,[(25,44),(29,47),(33,44)],CM[1])
def A():   # nghe dung, xo day thung do
    a=Art(); ped2(a,GD[3],RD[3],21); calf(a)
    pl(a,[(14,37),(10,42),(12,47),(20,48),(30,44),(34,38)],RD[2]); pl(a,[(14,38),(11,42),(13,46),(20,47),(30,43)],RD[3])
    spark(a,[(6,14),(52,18),(56,30)])
    return a
def B():   # nghe ngam bong lua
    a=Art(); ped2(a,GD[3],RD[3],21); calf(a)
    pl(a,[(23,39),(30,40),(36,36),(40,30)],'#4e8a2a'); pl(a,[(23,40),(30,41),(36,37),(40,31)],'#7cb83c')
    for x,y in ((38,30),(41,29),(43,31),(40,33),(44,34),(42,26),(45,28),(46,37)):
        a.part([ell(x,y,1.4,2,.6)],GD[2:],bias=.3)
    for x in (7,10,13,51,54,57):
        pl(a,[(x,55),(x-1,49+(x%3))],'#4e8a2a'); pl(a,[(x,55),(x+2,50+(x%2))],'#7cb83c')
    spark(a,[(52,16),(6,12)])
    return a
def C():   # nghe deo ach tap cay
    a=Art(); ped2(a,GD[3],RD[3],21); calf(a)
    wood=['#4a2408','#7a4414','#a86c28','#d09848']
    a.part(bez([(28,34),(33,28),(39,29),(41,34)],2.6,2.2),wood,bias=.14)
    pl(a,[(29,36),(32,46),(40,48),(52,46)],CM[1]); pl(a,[(40,33),(52,46)],CM[1])
    a.part([cap(51,46,61,38,1.6)],wood,bias=.2); a.part([cap(52,46,55,54,2,1.6)],wood,bias=.1)
    P_(a,[(52,52),(61,55),(53,57)],ST[3]); edge(a,[(52,52),(61,55),(53,57)])
    a.part([ell(59,37,2.2,2.2)],wood,bias=.2)
    spark(a,[(6,12),(52,18)])
    return a
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28)
W=Image.new('RGB',(600,3*590+6),(34,27,20)); d=ImageDraw.Draw(W)
for i,(fn,name,k) in enumerate([(A,'A · Nghé xỏ dây thừng','A'),(B,'B · Nghé ngậm bông lúa','B'),(C,'C · Nghé tập cày','C')]):
    y=i*590+6; art=fn(); xs=[p[0] for p in art.g]; ys=[p[1] for p in art.g]
    print(k,min(xs),min(ys),max(xs),max(ys))
    art.save('../v20/ng'+k); im=Image.open(f'../v20/ng{k}.png').convert('RGBA')
    d.rectangle((6,y,594,y+536),fill=(63,107,52)); b=im.resize((512,512),0); W.paste(b,(44,y+12),b)
    s=im.resize((60,60),Image.LANCZOS); W.paste(s,(528,y+470),s)
    d.text((300,y+560),name,font=f,fill=(255,211,90),anchor='mm')
W.save('../v20/nghe.png')
