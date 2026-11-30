# Flyers de guirnaldas navideñas (30/11). Precio de venta = costo x2 x1,21 redondeado a $100. Uso: python3 flyers_guirnaldas.py
import os
from PIL import Image, ImageDraw
import flyers_deco as fd
fd.PRICES.update({'g_estrellas':'$6.800','g_cerezo':'$6.800','g_abeja':'$8.500','g_bolitas':'$4.400','g_flores':'$5.800','g_corazon':'$6.100','g_arbol':'$10.900'})
fd.SETS['guirnaldas']=('GUIRNALDAS','Navidad con luz cálida',[
 ('g_estrellas','Guirnalda 28 estrellas','5 m, 220 V, enchufe'),
 ('g_cerezo','Guirnalda flor de cerezo','28 LED cálida, 4 m, 220 V'),
 ('g_abeja','Guirnalda abejas','28 LED cálida, 5 m, 220 V'),
 ('g_bolitas','Guirnalda bolitas','20 LED, 3 m, a pilas')])
fd.SETS['pilas']=('LUCES A PILAS','Para regalar y decorar tu rincón',[
 ('g_flores','Guirnalda flores rosa','2 m, luz cálida, a pilas'),
 ('g_corazon','Guirnalda corazones','Rosa, 20 luces, a pilas'),
 ('g_arbol','Árbol ramas flor LED','70 cm, cálida, a pilas')])
def fit(d,txt,font_fn,maxw,size):
    while d.textlength(txt,font=font_fn(size))>maxw: size-=1
    return font_fn(size)
def pilas():
    c=fd.flyer('pilas'); d=ImageDraw.Draw(c)
    x,y=60+510,270+465
    card=Image.new('RGB',(470,440),fd.CREAM)
    card.paste(fd.cover(Image.open(fd.D+'g_broche.png'),470,300),(0,0))
    cd=ImageDraw.Draw(card)
    cd.text((24,312),'Guirnalda con broches',font=fd.bold(28),fill=(20,20,20))
    cd.text((24,350),'10 LED cálida, 2 m, para fotos',font=fd.med(21),fill=(110,110,110))
    t='Corazón $7.200 · Estrella $6.800'
    cd.text((24,384),t,font=fit(cd,t,fd.bold,422,30),fill=(215,115,15))
    m=Image.new('L',(470,440),0); ImageDraw.Draw(m).rounded_rectangle((0,0,469,439),32,fill=255)
    c.paste(card,(x,y),m)
    return c
def honguitos():
    W,H=1080,1350
    c=Image.new('RGB',(W,H),fd.BG); d=ImageDraw.Draw(c)
    d.rectangle((60,60,150,66),fill=fd.OR)
    d.text((60,90),'VELADORES',font=fd.bold(88),fill=(255,255,255))
    d.text((62,200),'Un regalo que ilumina',font=fd.med(36),fill=(210,210,210))
    for i,(f,n,sub,price) in enumerate([('honguitos.jpg','Velador honguito','Verde y lila','$21.540'),('conejito_led.jpg','Velador LED con conejito','Recargable, rosa y celeste','$39.900')]):
        y=270+i*470
        card=Image.new('RGB',(960,440),fd.CREAM)
        card.paste(fd.contain(Image.open(fd.A+'infantiles/'+f),440,440),(0,0))
        cd=ImageDraw.Draw(card)
        cd.text((470,120),n,font=fit(cd,n,fd.bold,470,40),fill=(20,20,20))
        cd.text((470,185),sub,font=fd.med(28),fill=(110,110,110))
        cd.text((470,250),price,font=fd.bold(68),fill=(215,115,15))
        m=Image.new('L',(960,440),0); ImageDraw.Draw(m).rounded_rectangle((0,0,959,439),32,fill=255)
        c.paste(card,(60,y),m)
    d.rounded_rectangle((60,1200,1020,1320),30,fill=fd.OR)
    lg=fd.logo.copy(); lg.thumbnail((290,80)); d.rounded_rectangle((78,1214,378,1306),20,fill=fd.CREAM); c.paste(lg,(78+(300-lg.width)//2,1214+(92-lg.height)//2),lg)
    d.text((405,1212),'Pedí por WhatsApp',font=fd.med(30),fill=(20,20,20)); d.text((405,1248),'351 349 8646',font=fd.bold(48),fill=(20,20,20))
    return c
if __name__=='__main__':
    for k,f in (('guirnaldas',lambda: fd.flyer('guirnaldas')),('pilas',pilas),('honguitos',honguitos)):
        n={'guirnaldas':'2026-11-30_guirnaldas','pilas':'2026-11-30_guirnaldas_pilas','honguitos':'2026-11-30_veladores_honguitos'}[k]
        im=f(); im.save(n+'.jpg',quality=95); fd.story(im).save(n+'_estado.jpg',quality=95)
