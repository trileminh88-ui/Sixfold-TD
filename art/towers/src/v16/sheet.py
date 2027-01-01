from lv4 import *
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f1=ImageFont.truetype(F,28); f2=ImageFont.truetype(F,24)
T=[(3,'Hỏa'),(2,'Thủy'),(4,'Mộc'),(5,'Thổ'),(0,'Quang'),(1,'Ám')]
BG=(63,107,52); S=2.5; cw,ch=180,210; L=60
frames=[]
for f in range(12):
    W=L+cw*4; top=60
    c=Image.new('RGB',(W,top+ch*6+70+6*0+200),(34,27,20)); d=ImageDraw.Draw(c)
    for j,t in enumerate(['Cấp 1','Cấp 2','Cấp 3','Cấp 4']): d.text((L+j*cw+90,30),t,font=f1,fill=(255,211,90),anchor='mm')
    for r,(i,n) in enumerate(T):
        y=top+r*ch
        d.rectangle((L,y+2,W,y+ch-2),fill=BG); d.text((6,y+ch//2),n,font=f2,fill=(243,232,210),anchor='lm')
        for lv in (1,2,3,4):
            a=tower(i,lv,f).resize((cw,ch),Image.NEAREST); c.paste(a,(L+(lv-1)*cw,y),a)
    y=top+ch*6+20
    d.text((12,y),'Cỡ thật trên sân: cấp 3 / cấp 4',font=f2,fill=(243,232,210))
    y+=40; d.rectangle((0,y,W,y+120),fill=BG)
    for k,(i,n) in enumerate(T):
        for m,lv in enumerate((3,4)):
            a=tower(i,lv,f).resize((round(CW*.62*2),round(CH*.62*2)),Image.LANCZOS); c.paste(a,(6+k*130+m*0+(0),y+8),a) if lv==3 else None
    for k,(i,n) in enumerate(T):
        a=tower(i,3,f).resize((89,104),Image.LANCZOS); b=tower(i,4,f).resize((89,104),Image.LANCZOS)
    d.rectangle((0,y,W,y+200),fill=BG)
    for k,(i,n) in enumerate(T):
        for m,lv in enumerate((3,4)):
            a=tower(i,lv,f).resize((89,104),Image.LANCZOS); c.paste(a,(30+(k%3)*260+m*95,y+(k//3)*98),a)
    frames.append(c.crop((0,0,W,y+200)))
frames[0].save('tru cap 4.png')
pal=frames[0].quantize(255,dither=Image.Dither.NONE)
q=[x.quantize(palette=pal,dither=Image.Dither.NONE) for x in frames]
q[0].save('tru cap 4.gif',save_all=True,append_images=q[1:],duration=110,loop=0)
print(frames[0].size)
