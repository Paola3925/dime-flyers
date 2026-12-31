# Flyer 31/12: colgante lineal Torito con 5 tubos (tienda id 369; precios leídos de la tienda el 31/12/2026, sin ajustes que lo pisen).
# Uso: python3 flyer_torito_3112.py
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import flyers_deco as fd
from flyers_deco import bold,med,logo,BG,OR,CREAM
from flyers_candil import rmask
HERE=fd.HERE; DARK=(20,20,20); GREY=(110,110,110)
W,H=1080,1350; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
d.rectangle((60,50,150,56),fill=OR)
d.text((60,70),'COLGANTE LINEAL TORITO',font=bold(66),fill=(255,255,255))
d.text((62,160),'Base de 103 cm + 5 tubos de 50 cm · negro texturado',font=med(30),fill=(210,210,210))
ph=Image.open(f'{HERE}/assets/candil/torito_5_tubos_ambiente.jpg').convert('RGB').resize((560,700),Image.LANCZOS)
card=Image.new('RGB',(560,700),CREAM); card.paste(ph,(0,0)); c.paste(card,(60,230),rmask(card.size,32))
r=Image.new('RGB',(380,300),CREAM); rd=ImageDraw.Draw(r)
rd.text((22,16),'Con 5 tubos',font=bold(40),fill=DARK); rd.text((22,70),'Precio del conjunto',font=med(26),fill=GREY)
rd.text((22,150),'$151.343,46',font=bold(52),fill=(215,115,15)); rd.text((22,225),'No incluye lámparas',font=med(26),fill=GREY)
c.paste(r,(640,230),rmask(r.size,28))
for k,(a,b,p) in enumerate([('Base sola','Hasta 5 colgantes','$36.103,06'),('Cada tubo','50 cm · GU10','$23.048,08')]):
    y=550+k*195; q=Image.new('RGB',(380,180),CREAM); qd=ImageDraw.Draw(q)
    qd.text((22,14),a,font=bold(36),fill=DARK); qd.text((22,62),b,font=med(26),fill=GREY); qd.text((22,106),p,font=bold(40),fill=(215,115,15))
    c.paste(q,(640,y),rmask(q.size,28))
d.text((60,970),'Podés poner hasta 5 colgantes o menos, por ejemplo 3',font=med(30),fill=(255,255,255))
d.text((60,1020),'Para lámpara GU10 (no incluida)',font=med(28),fill=(210,210,210))
d.text((60,1085),'Más en www.dimeiluminacion.com.ar',font=med(30),fill=OR)
t='Pagando en efectivo tenés descuento especial'
d.text(((W-d.textlength(t,font=med(30)))/2,1150),t,font=med(30),fill=OR)
d.rounded_rectangle((60,1198,1020,1322),30,fill=OR)
lg=logo.copy(); lg.thumbnail((290,80)); d.rounded_rectangle((78,1214,378,1306),20,fill=CREAM); c.paste(lg,(78+(300-lg.width)//2,1214+(92-lg.height)//2),lg)
d.text((405,1204),'Pedí por WhatsApp',font=med(27),fill=DARK)
d.text((405,1232),'351 349 8646',font=bold(46),fill=DARK)
d.text((405,1286),'Recta Martinoli 8791 · Córdoba',font=med(23),fill=DARK)
c.save(f'{HERE}/2026-12-31_colgante_torito.jpg',quality=95)
fd.story(c,'NOVEDAD EN DIME').save(f'{HERE}/2026-12-31_colgante_torito_estado.jpg',quality=95)
