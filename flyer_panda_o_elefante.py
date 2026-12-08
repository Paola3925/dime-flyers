# Mar 8/12: historia encuesta "¿Panda o elefante?" (tienda ids 92 y 91, $43.000 c/u). Uso: python3 flyer_panda_o_elefante.py [AAAA-MM-DD]
import os,sys,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageChops
import flyers_deco as fd
from flyers_deco import bold,med,logo,BG,OR,CREAM
HERE=fd.HERE; D=HERE+'/assets/infantiles/'; DARK=(20,20,20); W,H=1080,1350
def rmask(size,r=32):
    m=Image.new('L',size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,size[0]-1,size[1]-1),r,fill=255); return m
def center(d,y,t,f,fill,cx=W/2):
    d.text((cx-d.textlength(t,font=f)/2,y),t,font=f,fill=fill)
def photo(name,w,h):
    im=Image.open(D+name).convert('RGB'); bg=im.getpixel((2,2))
    if sum(bg)>600:  # fondo claro: recortar margen
        box=ImageChops.difference(im,Image.new('RGB',im.size,(255,255,255))).convert('L').point(lambda v:255 if v>18 else 0).getbbox()
        im=im.crop(box); r=min((w-50)/im.width,(h-50)/im.height); bg=(255,255,255)
    else: r=max(w/im.width,h/im.height)
    im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
    b=Image.new('RGB',(w,h),bg); b.paste(im,((w-im.width)//2,(h-im.height)//2)); return b
def flyer():
    c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    d.rectangle((60,56,150,62),fill=OR)
    d.text((60,80),'¿PANDA O',font=bold(100),fill=(255,255,255))
    d.text((60,190),'ELEFANTE?',font=bold(100),fill=OR)
    d.text((62,325),'¿Cuál regalarías esta Navidad?',font=med(42),fill=(215,215,215))
    for i,(f,n) in enumerate([('prod_panda_azul.jpg','Panda con bambú'),('elefante_store.jpg','Elefante')]):
        card=Image.new('RGB',(465,640),CREAM); card.paste(photo(f,465,500),(0,0)); cd=ImageDraw.Draw(card)
        center(cd,515,n,bold(36),DARK,232); center(cd,560,'$43.000',bold(54),(215,115,15),232)
        c.paste(card,(60+i*495,405),rmask(card.size))
    center(d,1066,'Contanos cuál te gusta más',bold(40),(255,255,255))
    center(d,1126,'Descuento especial pagando en EFECTIVO',bold(34),OR)
    d.rounded_rectangle((60,1190,1020,1322),30,fill=OR)
    lg=logo.copy(); lg.thumbnail((280,80)); d.rounded_rectangle((76,1206,376,1306),20,fill=CREAM); c.paste(lg,(76+(300-lg.width)//2,1206+(100-lg.height)//2),lg)
    d.text((410,1197),'Pedí por WhatsApp',font=med(28),fill=DARK); d.text((410,1229),'351 349 8646',font=bold(46),fill=DARK)
    d.text((410,1285),'Recta Martinoli 8791 · Córdoba',font=med(22),fill=DARK)
    return c
if __name__=='__main__':
    day=sys.argv[1] if len(sys.argv)>1 else datetime.date.today().isoformat()
    f=flyer(); f.save(f'{HERE}/{day}_panda_o_elefante.jpg',quality=95)
    fd.story(f,'REGALOS CON LUZ').save(f'{HERE}/{day}_panda_o_elefante_estado.jpg',quality=95)
