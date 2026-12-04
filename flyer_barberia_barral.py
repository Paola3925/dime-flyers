# Flyer "Así quedó": barral 1,70 m con cabezales para dicroica LED instalado en una barbería (foto real de la dueña, 4/12).
# Uso: python3 flyer_barberia_barral.py [AAAA-MM-DD]
import os,sys,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
import flyers_deco as fd
from flyers_deco import bold,med,logo,BG,OR,CREAM
HERE=fd.HERE; SRC=HERE+'/assets/originales/2026-12-04_barberia_barral_original.jpg'
DARK=(20,20,20)
def retoque():
    im=Image.open(SRC).convert('RGB')
    im=ImageEnhance.Contrast(im).enhance(1.08); im=ImageEnhance.Brightness(im).enhance(1.03)
    im=ImageEnhance.Color(im).enhance(1.05); im=im.filter(ImageFilter.UnsharpMask(radius=2,percent=60,threshold=3))
    return im
def rmask(size,r=30):
    m=Image.new('L',size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,size[0]-1,size[1]-1),r,fill=255); return m
def flyer(foto):
    W,H=1080,1350; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    d.rectangle((60,60,150,66),fill=OR)
    d.text((60,82),'ASÍ QUEDÓ',font=bold(84),fill=(255,255,255))
    d.text((62,190),'La iluminación de una barbería, con productos de Dime',font=med(30),fill=(215,215,215))
    pw,ph=960,720; ratio=pw/ph; w=foto.width; h=int(w/ratio); y0=230
    c.paste(foto.crop((0,y0,w,y0+h)).resize((pw,ph),Image.LANCZOS),(60,250),rmask((pw,ph)))
    # banda con lo que compraron
    d.rounded_rectangle((60,990,1020,1160),28,fill=CREAM)
    d.text((90,1008),'Barral de 1,70 m',font=bold(40),fill=DARK)
    d.text((90,1060),'con cabezales para dicroica + lámparas LED',font=med(28),fill=(90,90,90))
    d.text((90,1104),'¿Querés algo así para tu local? Te asesoramos.',font=bold(26),fill=(222,118,10))
    d.rounded_rectangle((60,1186,1020,1316),30,fill=OR)
    lg=logo.copy(); lg.thumbnail((280,76)); d.rounded_rectangle((76,1200,376,1302),20,fill=CREAM); c.paste(lg,(76+(300-lg.width)//2,1200+(102-lg.height)//2),lg)
    d.text((415,1196),'Pedí por WhatsApp',font=med(30),fill=DARK); d.text((415,1230),'351 349 8646',font=bold(48),fill=DARK)
    d.text((415,1284),'Recta Martinoli 8791 · Córdoba',font=med(22),fill=DARK)
    return c
if __name__=='__main__':
    day=sys.argv[1] if len(sys.argv)>1 else datetime.date.today().isoformat()
    foto=retoque(); foto.save(f'{HERE}/assets/originales/{day}_barberia_barral_retocada.jpg',quality=92)
    f=flyer(foto); f.save(f'{HERE}/{day}_barberia_barral.jpg',quality=95)
    fd.story(f,'TRABAJOS CON DIME').save(f'{HERE}/{day}_barberia_barral_estado.jpg',quality=95)
