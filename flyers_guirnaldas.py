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
def pilas():
    c=fd.flyer('pilas'); d=ImageDraw.Draw(c)
    x,y=60+510,270+465
    d.rounded_rectangle((x,y,x+470,y+440),32,fill=fd.OR)
    d.text((x+30,y+90),'Más modelos',font=fd.bold(40),fill=(20,20,20))
    d.text((x+30,y+145),'en la tienda',font=fd.bold(40),fill=(20,20,20))
    d.text((x+30,y+230),'tinyurl.com/Dimeilumina',font=fd.med(26),fill=(20,20,20))
    d.text((x+30,y+290),'Pagando en efectivo',font=fd.med(24),fill=(20,20,20))
    d.text((x+30,y+322),'tenés descuento',font=fd.med(24),fill=(20,20,20))
    return c
if __name__=='__main__':
    for k,f in (('guirnaldas',lambda: fd.flyer('guirnaldas')),('pilas',pilas)):
        n={'guirnaldas':'2026-11-30_guirnaldas','pilas':'2026-11-30_guirnaldas_pilas'}[k]
        im=f(); im.save(n+'.jpg',quality=95); fd.story(im).save(n+'_estado.jpg',quality=95)
