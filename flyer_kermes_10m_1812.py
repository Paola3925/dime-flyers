# Flyer 18/12: kermés 10 m (video de Paola 17/12). Precio $58.000 indicado por la dueña (no está en la tienda). Uso: python3 flyer_kermes_10m_1812.py
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import flyers_deco as fd
from flyers_deco import bold,med,logo,BG,OR,CREAM
from flyers_candil import rmask
HERE=fd.HERE; DARK=(20,20,20)
def cover(path,w,h):
    im=Image.open(path).convert('RGB'); s=max(w/im.width,h/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    x=(im.width-w)//2; y=(im.height-h)//2; return im.crop((x,y,x+w,y+h))
W,H=1080,1350; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
d.rectangle((60,50,150,56),fill=OR)
d.text((60,70),'KERMÉS SOLAR 10 M',font=bold(84),fill=(255,255,255))
d.text((62,176),'Panel solar o carga USB · RGB, cálida y fría · Control remoto',font=med(28),fill=(210,210,210))
for k,(f,x) in enumerate([('kermes10m_colores.jpg',60),('kermes10m_calida.jpg',552)]):
    card=cover(f'{HERE}/assets/deco/{f}',468,560); c.paste(card,(x,240),rmask(card.size,32))
d.rounded_rectangle((60,830,1020,1010),36,fill=OR)
t='$58.000'; d.text(((W-d.textlength(t,font=bold(130)))/2,850),t,font=bold(130),fill=DARK)
t2='Para tu patio, quincho o fiesta'; d.text(((W-d.textlength(t2,font=med(34)))/2,1030),t2,font=med(34),fill=(255,255,255))
t3='www.dimeiluminacion.com.ar'; d.text(((W-d.textlength(t3,font=bold(40)))/2,1085),t3,font=bold(40),fill=OR)
t4='Pagando en efectivo tenés descuento especial'; d.text(((W-d.textlength(t4,font=med(28)))/2,1150),t4,font=med(28),fill=(210,210,210))
d.rounded_rectangle((60,1198,1020,1322),30,fill=OR)
lg=logo.copy(); lg.thumbnail((290,80)); d.rounded_rectangle((78,1214,378,1306),20,fill=CREAM); c.paste(lg,(78+(300-lg.width)//2,1214+(92-lg.height)//2),lg)
d.text((405,1204),'Pedí por WhatsApp',font=med(27),fill=DARK); d.text((405,1232),'351 349 8646',font=bold(46),fill=DARK); d.text((405,1286),'Recta Martinoli 8791 · Córdoba',font=med(23),fill=DARK)
c.save(f'{HERE}/2026-12-18_kermes_10m.jpg',quality=95)
fd.story(c,'NOVEDAD PARA LAS FIESTAS').save(f'{HERE}/2026-12-18_kermes_10m_estado.jpg',quality=95)
