from flag import *
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f1=ImageFont.truetype(F,28); f2=ImageFont.truetype(F,24)
T=[(3,'Hỏa'),(2,'Thủy'),(4,'Mộc'),(5,'Thổ'),(0,'Quang'),(1,'Ám')]
BG=(63,107,52); BASE=(34,27,20)
W=792; cw,ch=264,288
frames=[]
for f in range(12):
    c=Image.new('RGB',(W,56+ch+56+2*230+60+2*112),BASE); d=ImageDraw.Draw(c)
    for k,t in enumerate(['Cấp 3','A. Cờ phướn','B. Cờ hội']): d.text((k*cw+cw//2,28),t,font=f1,fill=(255,211,90),anchor='mm')
    d.rectangle((0,56,W,56+ch),fill=BG)
    for k,(lv,st) in enumerate([(3,'phuon'),(4,'phuon'),(4,'cohoi')]):
        a=tower(3,lv,f,st).resize((cw,ch),Image.NEAREST); c.paste(a,(k*cw,56),a)
    y=56+ch+12; d.text((12,y),'A trên 6 trụ nguyên tố',font=f2,fill=(243,232,210)); y+=44
    d.rectangle((0,y,W,y+460),fill=BG)
    for k,(i,n) in enumerate(T):
        a=tower(i,4,f).resize((220,240),Image.NEAREST); c.paste(a,(22+(k%3)*264,y-6+(k//3)*226),a)
    y+=472; d.text((12,y),'Cỡ gần thật: cấp 3, A, B',font=f2,fill=(243,232,210)); y+=40
    d.rectangle((0,y,W,y+224),fill=BG)
    for r,i in enumerate((3,0)):
        for k,(lv,st) in enumerate([(3,'phuon'),(4,'phuon'),(4,'cohoi')]):
            a=tower(i,lv,f,st).resize((110,120),Image.LANCZOS); c.paste(a,(k*cw+77,y+r*108),a)
    frames.append(c.crop((0,0,W,y+228)))
frames[0].save('co phuong.png')
pal=frames[0].quantize(255,dither=Image.Dither.NONE)
q=[x.quantize(palette=pal,dither=Image.Dither.NONE) for x in frames]
q[0].save('co phuong cap 4.gif',save_all=True,append_images=q[1:],duration=110,loop=0)
