s=open('five.py').read()
i=s.index('def fx_earth'); j=s.index('def creep')
s=s[:i]+'''# hieu ung dat da duyet (v9): mo dat boc trung, nui phu co troi len hat quai
EA=[C('#3a1c0a'),C('#7a4a20'),C('#b8823c'),C('#e8c070'),C('#fff0c0')]
GR=[C('#136030'),C('#26963a'),C('#6ccc3c'),C('#c8f468')]
def noise(a,b=0):
    def h(i,j): return (math.sin(i*127.1+j*311.7)*43758.5453)%1
    i,j=math.floor(a),math.floor(b); u,v=a-i,b-j; u=u*u*(3-2*u); v=v*v*(3-2*v)
    return (h(i,j)*(1-u)+h(i+1,j)*u)*(1-v)+(h(i,j+1)*(1-u)+h(i+1,j+1)*u)*v
def upness(t): return (0,.4,.85,1,1,1,.75,.45,.18)[t-15] if 15<=t<=23 else 0
def fx_earth(s,k,t,m0,tg):
    d=ImageDraw.Draw(s); gy=int(tg[1])+7; HX=int(tg[0])
    H=(16,25,36)[k]; Wd=(11,15,19)[k]
    if 13<=t<=17:
        for j in range(3):
            u=max(0,min(1,(t-12)/4*1.4-j*.2))
            if 0<u<1:
                x=m0[0]+4+(HX+Wd-m0[0]-4)*u; r=(3+k)*(1-u*.4)
                d.ellipse([x-r,gy-1-r,x+r,gy-1+r*.5],fill=EA[2]); d.ellipse([x-r*.6-1,gy-1-r*.8-1,x,gy-2],fill=EA[3])
    up=upness(t)
    if up>0:
        hh=H*up; px=s.load()
        for i in range(-Wd,Wd+1):
            u=(i+Wd)/(2*Wd); prof=max(1-abs(u-.5)/.3,(1-abs(u-.2)/.2)*.62,(1-abs(u-.8)/.2)*.7,0)
            h=round(hh*prof+(noise(i*.5,3)-.5)*3); x=HX+i
            if not 0<=x<W_ or h<=0: continue
            cap=h-4-noise(i*.8,9)*3
            for j in range(h):
                y=gy+2-j
                if j>cap: c=GR[2] if i<0 else GR[1]
                elif i<-Wd*.4: c=EA[2]
                elif i<4: c=EA[1] if noise(i*.3,j*.3)>.55 else EA[2]
                else: c=EA[0] if noise(i*.3,j*.3)>.5 else EA[1]
                if 0<=y<H_: px[x,y]=c
            if 0<=gy+2-h<H_: px[x,gy+2-h]=(26,14,24,255)
            if h>3 and 0<=gy+3-h<H_: px[x,gy+3-h]=GR[3]
    if 16<=t<=23:
        u=(t-16)/8
        ring(s,HX,gy,Wd+4+u*12,EA[3],int(255*(1-u*.7))); 
        for sg,seed in ((-1,52),(1,53)):
            rnd=random.Random(seed)
            for n in range(5+k*2):
                an=rnd.random()*6.283; sp=(.4+rnd.random()*.6)*(12+k*5)
                x=HX+sg*Wd*.6+math.cos(an)*sp*u; y=gy-6+math.sin(an)*sp*u*.6-14*u*rnd.random()+22*u*u
                if u<.85: d.rectangle([x,y,x+(1 if u<.5 else 0),y+(1 if u<.5 else 0)],fill=EA[4-n%2-(u>.6)])
'''+s[j:]
# ga mo xuong dat, quai bi hat len
s=s.replace("    ov=pose(im,cut,dy,w,x0,side)","""    if cfg['fx'] is fx_earth: dy={10:-1,11:-2,12:-2,13:2,14:3,15:2}.get(t,breathe); dx={13:-2,14:-2,15:-1}.get(t,0)
    ov=pose(im,cut,dy,w,x0,side)""")
s=s.replace("    creep(d,tg[0],tg[1],hit)\n    cfg['fx'](s,k,t,(ox+mouth[0]+dx,oy+mouth[1]+dy),tg)","""    if cfg['fx'] is fx_earth:
        cfg['fx'](s,k,t,(ox+mouth[0]+dx,oy+mouth[1]+dy),tg); d=ImageDraw.Draw(s)
        creep(d,tg[0],tg[1]-int((10,17,24)[k]*upness(t)),t in (16,17))
    else:
        creep(d,tg[0],tg[1],hit)
        cfg['fx'](s,k,t,(ox+mouth[0]+dx,oy+mouth[1]+dy),tg)""")
s=s.replace("title=['Dạng 1 · Đá sỏi','Dạng 2 · Đá tảng','Dạng 3 · Núi trồi']","title=['Dạng 1 · Mô đất','Dạng 2 · Đồi đất','Dạng 3 · Núi trồi']")
s=s.replace("for name,cfg in LINES.items():","for name,cfg in [(n,LINES[n]) for n in (sys.argv[1:] or LINES)]:")
s=s.replace("(11,15,17,20)","(14,16,18,22)")
open('five.py','w').write(s)
