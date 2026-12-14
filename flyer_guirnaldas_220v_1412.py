# Flyer 14/12: guirnaldas 220 V (precios verificados en la tienda, ids 104-106). Uso: python3 flyer_guirnaldas_220v_1412.py
from PIL import Image, ImageDraw
import flyers_deco as fd
W,H=1080,1350
c=Image.new('RGB',(W,H),fd.BG); d=ImageDraw.Draw(c)
d.rectangle((60,50,150,56),fill=fd.OR)
d.text((60,70),'AMBIENTÁ TUS FIESTAS',font=fd.bold(72),fill=(255,255,255))
d.text((62,166),'Guirnaldas LED cálidas para enchufar (220 V)',font=fd.med(34),fill=(210,210,210))
items=[('g_estrellas','28 estrellas','Guirnalda LED · 5 m','$6.800'),
       ('g_cerezo','Flor de cerezo','Guirnalda 28 LED · 4 m','$6.800'),
       ('g_abeja','Abejitas','Guirnalda 28 LED · 5 m','$8.500')]
for i,(f,n,sub,price) in enumerate(items):
    y=240+i*305
    card=Image.new('RGB',(960,285),fd.CREAM)
    card.paste(fd.cover(Image.open(fd.D+f+'.png').convert('RGB'),480,285),(0,0))
    cd=ImageDraw.Draw(card)
    cd.text((516,48),n,font=fd.bold(44),fill=(20,20,20))
    cd.text((518,110),sub,font=fd.med(28),fill=(100,100,100))
    cd.text((516,162),price,font=fd.bold(68),fill=(215,115,15))
    m=Image.new('L',(960,285),0); ImageDraw.Draw(m).rounded_rectangle((0,0,959,284),32,fill=255)
    c.paste(card,(60,y),m)
t='Pagando en efectivo tenés descuento especial'
d.text(((W-d.textlength(t,font=fd.med(30)))/2,1150),t,font=fd.med(30),fill=fd.OR)
d.rounded_rectangle((60,1198,1020,1322),30,fill=fd.OR)
lg=fd.logo.copy(); lg.thumbnail((290,80)); d.rounded_rectangle((78,1214,378,1306),20,fill=fd.CREAM); c.paste(lg,(78+(300-lg.width)//2,1214+(92-lg.height)//2),lg)
d.text((405,1204),'Pedí por WhatsApp',font=fd.med(27),fill=(20,20,20))
d.text((405,1232),'351 349 8646',font=fd.bold(46),fill=(20,20,20))
d.text((405,1286),'Recta Martinoli 8791 · Córdoba',font=fd.med(23),fill=(20,20,20))
c.save('2026-12-14_guirnaldas_220v.jpg',quality=95)
fd.story(c).save('2026-12-14_guirnaldas_220v_estado.jpg',quality=95)
