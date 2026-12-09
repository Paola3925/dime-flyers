# Historia "regalá luz para estudiar": lámparas de escritorio Candil (tienda ids 79-82). Uso: python3 flyer_escritorio_regalo.py [AAAA-MM-DD]
import os,sys,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import flyers_deco as fd
from flyers_deco import bold,med,logo,BG,OR,CREAM
from flyers_candil import SETS, photo, rmask
HERE=fd.HERE; DARK=(20,20,20); GREY=(110,110,110)
def flyer():
    W,H=1080,1350; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    d.rectangle((60,60,150,66),fill=OR)
    d.text((60,84),'REGALÁ LUZ PARA',font=bold(76),fill=(255,255,255))
    d.text((60,166),'ESTUDIAR Y CREAR',font=bold(76),fill=OR)
    d.text((62,262),'Lámparas de escritorio: ¿con cuál te quedás?',font=med(32),fill=(215,215,215))
    items=SETS['lamparas_escritorio'][2]; cw,ch=470,400
    for i,(f,n,s,p) in enumerate(items):
        x=60+(i%2)*510; y=325+(i//2)*425
        card=Image.new('RGB',(cw,ch),CREAM); card.paste(photo(f,cw,260),(0,0)); cd=ImageDraw.Draw(card)
        cd.text((24,270),n,font=bold(30),fill=DARK); cd.text((24,310),s,font=med(22),fill=GREY); cd.text((24,340),p,font=bold(40),fill=(215,115,15))
        c.paste(card,(x,y),rmask(card.size,28))
    t='Pagando en EFECTIVO tenés descuento especial'; fn=bold(30); tw=d.textlength(t,font=fn)
    d.text(((W-tw)/2,1162),t,font=fn,fill=OR)
    d.rounded_rectangle((60,1218,1020,1330),30,fill=OR)
    lg=logo.copy(); lg.thumbnail((260,70)); d.rounded_rectangle((76,1230,356,1318),20,fill=CREAM); c.paste(lg,(76+(280-lg.width)//2,1230+(88-lg.height)//2),lg)
    d.text((395,1224),'Pedí por WhatsApp',font=med(26),fill=DARK); d.text((395,1252),'351 349 8646',font=bold(42),fill=DARK)
    d.text((395,1300),'Recta Martinoli 8791 · Córdoba',font=med(20),fill=DARK)
    return c
if __name__=='__main__':
    day=sys.argv[1] if len(sys.argv)>1 else datetime.date.today().isoformat()
    f=flyer(); f.save(f'{HERE}/{day}_escritorio_regalo.jpg',quality=95)
    fd.story(f,'PARA REGALAR ESTA NAVIDAD').save(f'{HERE}/{day}_escritorio_regalo_estado.jpg',quality=95)
