# Flyer 12/12: guirnaldas a pilas. Precios de la tienda (ids 107-110) verificados el 12/12.
from PIL import Image, ImageDraw
import flyers_deco as fd
fd.PRICES.update({'g_bolitas':'$4.400','g_flores':'$5.800','g_corazon':'$6.100','g_broche':' '})
fd.SETS['pilas1212']=('LUCES A PILAS','Para regalar y decorar tu rincón',[
 ('g_bolitas','Guirnalda bolitas','20 LED, 3 m, a pilas'),
 ('g_flores','Guirnalda flores rosa','2 m, a pilas'),
 ('g_corazon','Guirnalda corazones','Rosa, 20 luces, a pilas'),
 ('g_broche','Guirnalda con broches','10 LED, 2 m, para fotos')])
c=fd.flyer('pilas1212'); d=ImageDraw.Draw(c)
# precio de broches en una sola línea que entre en la tarjeta
x,y=60+510,270+465
t='Corazón $7.200 · Estrella $6.800'; s=30
while d.textlength(t,font=fd.bold(s))>422: s-=1
d.text((x+24,y+386),t,font=fd.bold(s),fill=(215,115,15))
# pie con dirección y promo
d.rectangle((0,1190,1080,1350),fill=fd.BG)
d.rounded_rectangle((60,1190,1040,1336),30,fill=fd.OR)
lg=fd.logo.copy(); lg.thumbnail((290,80)); d.rounded_rectangle((78,1210,378,1318),20,fill=fd.CREAM)
c.paste(lg,(78+(300-lg.width)//2,1210+(108-lg.height)//2),lg)
d.text((408,1201),'Pedí por WhatsApp',font=fd.med(28),fill=(20,20,20))
d.text((408,1235),'351 349 8646',font=fd.bold(48),fill=(20,20,20))
d.text((408,1295),'Recta Martinoli 8791 · Córdoba',font=fd.med(23),fill=(20,20,20))
c.save('2026-12-12_guirnaldas_pilas.jpg',quality=95)
st=fd.story(c,'IDEAS PARA REGALAR')
ds=ImageDraw.Draw(st)
ds.text((60,1700),'Descuento especial pagando en efectivo',font=fd.bold(40),fill=(255,255,255))
ds.text((60,1765),'Lun a vie 9:30 a 19 · Sáb 10 a 13',font=fd.med(32),fill=(210,210,210))
st.save('2026-12-12_guirnaldas_pilas_estado.jpg',quality=95)
