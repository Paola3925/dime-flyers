# Aviso: martes 8/12/2026 (feriado) cerrado, dato de la dueña. Uso: python3 flyer_cerrado_8dic.py
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import flyers_deco as fd
from flyers_deco import bold,med,logo,BG,OR,CREAM
HERE=fd.HERE; DARK=(20,20,20); W,H=1080,1350
def center(d,y,t,f,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
def flyer():
    c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    d.rectangle((60,60,150,66),fill=OR)
    d.text((60,84),'AVISO',font=bold(96),fill=(255,255,255))
    d.text((60,186),'DE FERIADO',font=bold(96),fill=OR)
    d.rounded_rectangle((60,360,1020,940),40,fill=CREAM)
    center(d,410,'HOY MARTES',bold(100),DARK)
    center(d,525,'8 DE DICIEMBRE',bold(82),DARK)
    center(d,650,'CERRADO',bold(150),(222,118,10))
    center(d,845,'Mañana miércoles de 9:30 a 19 h',med(44),(90,90,90))
    center(d,990,'Pagando en EFECTIVO tenés descuento especial',bold(32),OR)
    center(d,1050,'Compras online: www.dimeiluminacion.com.ar',med(30),(215,215,215))
    d.rounded_rectangle((60,1150,1020,1316),30,fill=OR)
    lg=logo.copy(); lg.thumbnail((280,86)); d.rounded_rectangle((78,1170,378,1296),20,fill=CREAM); c.paste(lg,(78+(300-lg.width)//2,1170+(126-lg.height)//2),lg)
    d.text((415,1168),'Pedí por WhatsApp',font=med(30),fill=DARK); d.text((415,1204),'351 349 8646',font=bold(50),fill=DARK)
    d.text((415,1268),'Recta Martinoli 8791 · Córdoba',font=med(24),fill=DARK)
    return c
if __name__=='__main__':
    f=flyer(); f.save(f'{HERE}/2026-12-08_cerrado_martes8.jpg',quality=95)
    fd.story(f,'ESCRIBINOS POR WHATSAPP').save(f'{HERE}/2026-12-08_cerrado_martes8_estado.jpg',quality=95)
