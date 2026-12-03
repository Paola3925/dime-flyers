# Flyer 3/12: guirnaldas de luz para regalar (semana luces decorativas y regalos). Uso: python3 flyer_guirnaldas_regalo.py
from PIL import Image, ImageDraw
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from flyers_deco import D, BG, OR, CREAM, bold, med, logo, cover, contain, CONTAIN, PRICES

TITLE='GUIRNALDAS'; SUB='Para regalar y decorar en Navidad'
ITEMS=[('estrella_solar','Guirnalda estrellas','Solar, 5 m, 20 LED'),
       ('gota_solar','Guirnalda gotas','Solar, 5 m, luz cálida'),
       ('abeja_solar','Guirnalda abejas','Solar, 7 m, 50 luces'),
       ('tira_arroz','Guirnalda arroz','10 m, 220 V, efectos')]

def flyer():
    W,H=1080,1350
    c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    d.rectangle((60,58,150,66),fill=OR)
    d.text((60,92),TITLE,font=bold(96),fill=(255,255,255))
    d.text((62,198),SUB,font=med(36),fill=(225,225,225))
    for i,(k,n,s) in enumerate(ITEMS):
        x=60+(i%2)*510; y=268+(i//2)*450
        card=Image.new('RGB',(470,420),CREAM)
        card.paste((contain if k in CONTAIN else cover)(Image.open(D+k+'.png'),470,262),(0,0))
        cd=ImageDraw.Draw(card)
        cd.text((26,276),n,font=bold(29),fill=(20,20,20))
        cd.text((26,314),s,font=med(21),fill=(110,110,110))
        cd.text((26,342),PRICES[k],font=bold(44),fill=(215,115,15))
        m=Image.new('L',(470,420),0); ImageDraw.Draw(m).rounded_rectangle((0,0,469,419),32,fill=255)
        c.paste(card,(x,y),m)
    d.rounded_rectangle((60,1170,1040,1315),30,fill=OR)
    d.rounded_rectangle((76,1186,380,1300),20,fill=CREAM)
    lg=logo.copy(); lg.thumbnail((280,90)); c.paste(lg,(76+(304-lg.width)//2,1186+(114-lg.height)//2),lg)
    d.text((415,1188),'Pedí por WhatsApp',font=med(28),fill=(20,20,20))
    d.text((415,1222),'351 349 8646',font=bold(50),fill=(20,20,20))
    d.text((415,1280),'Recta Martinoli 8791 · Córdoba',font=med(22),fill=(20,20,20))
    return c

def story(im):
    W,H=1080,1920; y=(H-im.height)//2
    c=Image.new('RGB',(W,H),BG); c.paste(im,(0,y)); d=ImageDraw.Draw(c)
    d.text((60,y-140),'NOVEDAD EN DIME',font=bold(56),fill=OR)
    d.text((60,y+im.height+40),'Pagando en efectivo tenés descuento',font=med(34),fill=(230,230,230))
    return c

if __name__=='__main__':
    f=flyer(); f.save(HERE+'/2026-12-03_guirnaldas_regalo.jpg',quality=92)
    story(f).save(HERE+'/2026-12-03_guirnaldas_regalo_estado.jpg',quality=92)
