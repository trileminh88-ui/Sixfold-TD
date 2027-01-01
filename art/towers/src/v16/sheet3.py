from fx4 import *
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f1=ImageFont.truetype(F,28); f2=ImageFont.truetype(F,24)
T=[(3,'Hỏa: tàn lửa'),(2,'Thủy: giọt nước'),(4,'Mộc: lá'),(5,'Thổ: đá vụn'),(0,'Quang: tia vàng'),(1,'Ám: đốm tím')]
BG=(63,107,52); W=864; frames=[]
for f in range(N):
    c=Image.new('RGB',(W,3*330+60+120),(34,27,20)); d=ImageDraw.Draw(c)
    for k,(i,n) in enumerate(T):
        x=(k%2)*432; y=(k//2)*330
        d.rectangle((x+2,y+38,x+430,y+328),fill=BG); d.text((x+216,y+20),n,font=f2,fill=(255,211,90),anchor='mm')
        a=tower(i,4,f).resize((288,288),Image.NEAREST); c.paste(a,(x+90,y+40),a)
    y=990; d.text((12,y+10),'Cỡ gần thật: cấp 3, rồi cấp 4',font=f2,fill=(243,232,210))
    d.rectangle((0,y+46,W,y+180),fill=BG)
    for k,(i,n) in enumerate(T):
        for m,lv in enumerate((3,4)) if k<3 else []:
            a=tower(i,lv,f).resize((120,120),Image.LANCZOS); c.paste(a,(30+k*280+m*115,y+50),a)
    frames.append(c)
frames[10].save('chk fx.png')
pal=Image.new('RGB',(W,c.height*3))
for k,j in enumerate((0,8,16)): pal.paste(frames[j],(0,c.height*k))
pal=pal.quantize(255,dither=Image.Dither.NONE)
q=[x.quantize(palette=pal,dither=Image.Dither.NONE) for x in frames]
q[0].save('co hoi cap 4.gif',save_all=True,append_images=q[1:],duration=90,loop=0,optimize=True)
