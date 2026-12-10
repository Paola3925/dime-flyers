# Flyers con fotos reales sacadas de los videos de la dueña (10/12). Uso: python3 flyers_video_solares.py
# PRECIOS: revisar SIEMPRE la tienda antes de publicar. Sin precio = "Consultá precio".
from PIL import Image, ImageDraw
from flyers_deco import bold, med, cover, logo, BG, OR, CREAM, HERE, D, story
W,H=1080,1350
GUIR=[('estrellas','Estrellas','5 m · 20 LED','$14.500'),
 ('gotas','Gotitas','5 m · luz cálida','$16.500'),
 ('abejas','Abejitas','7 m','$26.600'),
 ('mariposas','Mariposas','Solar',None),
 ('loto','Flor de loto','Cálida o multicolor',None),
 ('pelotitas','Pelotitas','Con control remoto',None)]
KER=[('kermes_10m',['Multicolor','y cálida'],'10 metros · solar','Con control remoto'),
 ('kermes_vintage',['Estilo','vintage'],'5 metros','Lamparitas cálidas'),
 ('kermes_globos',['Globos'],'5 metros','Cálida o multicolor')]
def round_paste(c,im,xy,r):
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.width-1,im.height-1),r,fill=255); c.paste(im,xy,m)
def base(title,sub,size):
    c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    d.rectangle((60,48,150,54),fill=OR)
    d.text((60,70),title,font=bold(size),fill=(255,255,255))
    d.text((62,178),sub,font=med(33),fill=(210,210,210))
    d.text((540,1160),'Descuento especial pagando en EFECTIVO',font=bold(30),fill=OR,anchor='mm')
    d.rounded_rectangle((60,1195,1020,1320),30,fill=OR)
    d.rounded_rectangle((78,1211,378,1304),20,fill=CREAM)
    lg=logo.copy(); lg.thumbnail((280,78)); c.paste(lg,(78+(300-lg.width)//2,1211+(93-lg.height)//2),lg)
    d.text((405,1203),'Pedí por WhatsApp',font=med(26),fill=(20,20,20))
    d.text((405,1232),'351 349 8646',font=bold(44),fill=(20,20,20))
    d.text((405,1286),'Recta Martinoli 8791 · Córdoba',font=med(22),fill=(20,20,20))
    return c,d
def guirnaldas():
    c,d=base('GUIRNALDAS SOLARES','Sin enchufe y sin gasto de luz · Elegí tu forma',68)
    for i,(k,n,s,p) in enumerate(GUIR):
        x=60+(i%3)*327; y=245+(i//3)*445
        card=Image.new('RGB',(306,430),CREAM)
        card.paste(cover(Image.open(D+'video_'+k+'.jpg'),306,300),(0,0))
        cd=ImageDraw.Draw(card)
        cd.text((18,308),n,font=bold(29),fill=(20,20,20))
        cd.text((18,346),s,font=med(20),fill=(100,100,100))
        cd.text((18,376),p or 'Consultá precio',font=bold(34 if p else 26),fill=(215,115,15))
        round_paste(c,card,(x,y),28)
    return c
def kermes():
    c,d=base('LUCES KERMÉS','Para tu patio, tu galería y tus fiestas',84)
    for i,(k,n,m,s) in enumerate(KER):
        y=245+i*295
        card=Image.new('RGB',(960,280),CREAM)
        card.paste(cover(Image.open(D+'video_'+k+'.jpg'),500,280),(0,0))
        cd=ImageDraw.Draw(card); ty=22
        for line in n:
            cd.text((530,ty),line,font=bold(42),fill=(20,20,20)); ty+=50
        cd.text((530,ty+8),m,font=bold(30),fill=(215,115,15))
        cd.text((530,ty+52),s,font=med(27),fill=(100,100,100))
        cd.text((530,232),'Consultá precio',font=med(24),fill=(215,115,15))
        round_paste(c,card,(60,y),28)
    return c
if __name__=='__main__':
    for name,fn in (('guirnaldas_formas',guirnaldas),('kermes_modelos',kermes)):
        f=fn(); f.save(f'{HERE}/2026-12-10_{name}.jpg',quality=95)
        story(f,'NOVEDAD EN DIME').save(f'{HERE}/2026-12-10_{name}_estado.jpg',quality=95)
