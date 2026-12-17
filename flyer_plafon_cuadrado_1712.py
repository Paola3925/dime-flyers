# Flyer 17/12: plafón LED cuadrado negro 18/28/36 W (tienda ids 156, 157, 158; precios leídos 17/12). Uso: python3 flyer_plafon_cuadrado_1712.py
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import flyers_deco as fd
from flyers_deco import bold,med,logo,BG,OR,CREAM
from flyers_candil import rmask
HERE=fd.HERE; DARK=(20,20,20); GREY=(110,110,110)
W,H=1080,1350; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
d.rectangle((60,50,150,56),fill=OR)
d.text((60,70),'PLAFÓN LED CUADRADO',font=bold(70),fill=(255,255,255))
d.text((62,162),'Negro texturado · LED incorporado: no necesita lámpara',font=med(30),fill=(210,210,210))
ph=Image.open(f'{HERE}/assets/candil/plafon_cuadrado_negro.jpg').convert('RGB').resize((600,600),Image.LANCZOS)
card=Image.new('RGB',(600,600),CREAM); card.paste(ph,(0,0)); c.paste(card,(60,230),rmask(card.size,32))
rows=[('18 W','22 x 22 cm','$20.785,86'),('28 W','30 x 30 cm','$31.585,29'),('36 W','45 x 45 cm','$81.678,01')]
for i,(w,sz,p) in enumerate(rows):
    y=230+i*210; r=Image.new('RGB',(340,180),CREAM); rd=ImageDraw.Draw(r)
    rd.text((22,14),w,font=bold(44),fill=DARK); rd.text((22,70),sz,font=med(26),fill=GREY)
    rd.text((22,108),p,font=bold(40),fill=(215,115,15))
    c.paste(r,(680,y),rmask(r.size,28))
d.text((60,870),'Plafón LED de aplicar Candil',font=med(32),fill=(255,255,255))
d.text((60,920),'El de 36 W: luz fría o cálida',font=med(28),fill=(210,210,210))
d.text((60,1040),'Más en www.dimeiluminacion.com.ar',font=med(30),fill=OR)
t='Pagando en efectivo tenés descuento especial'
d.text(((W-d.textlength(t,font=med(30)))/2,1150),t,font=med(30),fill=OR)
d.rounded_rectangle((60,1198,1020,1322),30,fill=OR)
lg=logo.copy(); lg.thumbnail((290,80)); d.rounded_rectangle((78,1214,378,1306),20,fill=CREAM); c.paste(lg,(78+(300-lg.width)//2,1214+(92-lg.height)//2),lg)
d.text((405,1204),'Pedí por WhatsApp',font=med(27),fill=DARK)
d.text((405,1232),'351 349 8646',font=bold(46),fill=DARK)
d.text((405,1286),'Recta Martinoli 8791 · Córdoba',font=med(23),fill=DARK)
c.save(f'{HERE}/2026-12-17_plafon_led_cuadrado.jpg',quality=95)
fd.story(c,'PARA RENOVAR TU LUZ').save(f'{HERE}/2026-12-17_plafon_led_cuadrado_estado.jpg',quality=95)
