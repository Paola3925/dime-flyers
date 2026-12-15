# Historia 15/12: veladores recargables Candil negros (precios de la tienda, ids 87-89, verificados 15/12). Uso: python3 flyer_veladores_recargables_1512.py
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import flyers_deco as fd
from flyers_deco import bold,med,logo,BG,OR,CREAM
from flyers_candil import photo, rmask
HERE=fd.HERE; DARK=(20,20,20); GREY=(110,110,110)
W,H=1080,1350; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
d.rectangle((60,50,150,56),fill=OR)
d.text((60,70),'AMBIENTÁ TUS FIESTAS',font=bold(72),fill=(255,255,255))
d.text((62,166),'Veladores recargables: luz sin cables ni enchufe',font=med(34),fill=(210,210,210))
items=[('87_l_mpara_de_mesa_recargable_softy.jpg','Velador Softy','Recargable · luz arriba y abajo · negro','$27.700'),
       ('89_l_mpara_de_mesa_recargable_indu.jpg','Velador Indu','Recargable · 36 cm · regulable · negro','$55.200')]
for i,(f,n,sub,price) in enumerate(items):
    y=250+i*330
    card=Image.new('RGB',(960,310),CREAM); card.paste(photo(f,420,310),(0,0)); cd=ImageDraw.Draw(card)
    cd.text((456,50),n,font=bold(48),fill=DARK); cd.text((458,116),sub,font=med(25),fill=GREY)
    cd.text((456,176),price,font=bold(80),fill=(215,115,15))
    c.paste(card,(60,y),rmask(card.size,32))
d.rounded_rectangle((60,920,1020,1060),32,fill=CREAM)
d.text((96,946),'También: Velador Spicy',font=bold(38),fill=DARK)
d.text((96,1000),'Recargable · luz arriba y abajo · negro',font=med(25),fill=GREY)
d.text((700,962),'$28.800',font=bold(58),fill=(215,115,15))
t='Pagando en efectivo tenés descuento especial'
d.text(((W-d.textlength(t,font=med(30)))/2,1150),t,font=med(30),fill=OR)
d.rounded_rectangle((60,1198,1020,1322),30,fill=OR)
lg=logo.copy(); lg.thumbnail((290,80)); d.rounded_rectangle((78,1214,378,1306),20,fill=CREAM); c.paste(lg,(78+(300-lg.width)//2,1214+(92-lg.height)//2),lg)
d.text((405,1204),'Pedí por WhatsApp',font=med(27),fill=DARK)
d.text((405,1232),'351 349 8646',font=bold(46),fill=DARK)
d.text((405,1286),'Recta Martinoli 8791 · Córdoba',font=med(23),fill=DARK)
c.save(f'{HERE}/2026-12-15_veladores_recargables.jpg',quality=95)
fd.story(c,'PARA REGALAR ESTA NAVIDAD').save(f'{HERE}/2026-12-15_veladores_recargables_estado.jpg',quality=95)
