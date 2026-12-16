# Flyer 16/12: zapatillas para las luces de las fiestas (tienda ids 324, 326, 328; precios verificados 16/12). Uso: python3 flyer_zapatillas_1612.py
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import flyers_deco as fd
from flyers_deco import bold,med,logo,BG,OR,CREAM
from flyers_candil import rmask
HERE=fd.HERE; DARK=(20,20,20); GREY=(110,110,110)
def contain(path,w,h):
    im=Image.open(path).convert('RGB'); im.thumbnail((w-20,h-20)); b=Image.new('RGB',(w,h),(255,255,255)); b.paste(im,((w-im.width)//2,(h-im.height)//2)); return b
W,H=1080,1350; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
d.rectangle((60,50,150,56),fill=OR)
d.text((60,70),'ENCHUFÁ TUS LUCES',font=bold(72),fill=(255,255,255))
d.text((62,166),'Zapatillas con interruptor para las fiestas',font=med(34),fill=(210,210,210))
items=[('elec-007060.jpg','Zapatilla Star\'s 4 tomas','Multinorma · con interruptor y cable','$16.890'),
       ('elec-000501.jpg','Zapatilla TOP 4 tomas','Multinorma · con interruptor y cable','$21.435'),
       ('elec-000504.jpg','Zapatilla TOP 6 tomas','Multinorma · con interruptor y cable','$26.035')]
for i,(f,n,sub,price) in enumerate(items):
    y=240+i*305
    card=Image.new('RGB',(960,285),CREAM); card.paste(contain(f'{HERE}/assets/electricidad/{f}',400,285),(0,0)); cd=ImageDraw.Draw(card)
    cd.text((436,40),n,font=bold(42),fill=DARK); cd.text((438,100),sub,font=med(25),fill=GREY)
    cd.text((436,156),price,font=bold(72),fill=(215,115,15))
    c.paste(card,(60,y),rmask(card.size,32))
t='Pagando en efectivo tenés descuento especial'
d.text(((W-d.textlength(t,font=med(30)))/2,1150),t,font=med(30),fill=OR)
d.rounded_rectangle((60,1198,1020,1322),30,fill=OR)
lg=logo.copy(); lg.thumbnail((290,80)); d.rounded_rectangle((78,1214,378,1306),20,fill=CREAM); c.paste(lg,(78+(300-lg.width)//2,1214+(92-lg.height)//2),lg)
d.text((405,1204),'Pedí por WhatsApp',font=med(27),fill=DARK)
d.text((405,1232),'351 349 8646',font=bold(46),fill=DARK)
d.text((405,1286),'Recta Martinoli 8791 · Córdoba',font=med(23),fill=DARK)
c.save(f'{HERE}/2026-12-16_zapatillas_fiestas.jpg',quality=95)
fd.story(c,'LUCES Y REGALOS PARA LAS FIESTAS').save(f'{HERE}/2026-12-16_zapatillas_fiestas_estado.jpg',quality=95)
