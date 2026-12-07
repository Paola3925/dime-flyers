# Feed lunes 7/12: regalos con luz (honguito y conejito LED, stock confirmado 1/12). Uso: python3 flyer_honguitos_regalo.py [AAAA-MM-DD]
import os,sys,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageChops
import flyers_deco as fd
from flyers_deco import bold,med,logo,BG,OR,CREAM
HERE=fd.HERE; DARK=(20,20,20); GREY=(110,110,110)
def photo(name,w,h):
    im=Image.open(fd.A+'infantiles/'+name).convert('RGB')
    if name=='honguitos.jpg': ImageDraw.Draw(im).rectangle((515,130,600,185),fill=(255,255,255))  # mancha de la foto
    box=ImageChops.difference(im,Image.new('RGB',im.size,(255,255,255))).convert('L').point(lambda v:255 if v>18 else 0).getbbox()
    im=im.crop(box); r=min((w-40)/im.width,(h-40)/im.height)
    im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
    b=Image.new('RGB',(w,h),(255,255,255)); b.paste(im,((w-im.width)//2,(h-im.height)//2)); return b
def rmask(size,r=32):
    m=Image.new('L',size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,size[0]-1,size[1]-1),r,fill=255); return m
def flyer():
    W,H=1080,1350; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    d.rectangle((60,56,150,62),fill=OR)
    d.text((60,80),'REGALOS CON LUZ',font=bold(86),fill=(255,255,255))
    d.text((62,192),'Veladores para el cuarto de los chicos',font=med(36),fill=(210,210,210))
    items=[('honguitos.jpg','Velador','honguito','Verde y lila','$21.540'),
           ('conejito_led.jpg','Velador LED','conejito','Recargable, rosa y celeste','$39.900')]
    for i,(f,n1,n2,sub,price) in enumerate(items):
        card=Image.new('RGB',(960,415),CREAM); card.paste(photo(f,480,415),(0,0)); cd=ImageDraw.Draw(card)
        cd.text((520,78),n1,font=bold(44),fill=DARK); cd.text((520,132),n2,font=bold(44),fill=DARK)
        cd.text((520,202),sub,font=med(27),fill=GREY); cd.text((520,255),price,font=bold(70),fill=(215,115,15))
        c.paste(card,(60,262+i*435),rmask(card.size))
    t='Descuento especial pagando en EFECTIVO'; fn=bold(34)
    d.text(((W-d.textlength(t,font=fn))/2,1130),t,font=fn,fill=OR)
    d.rounded_rectangle((60,1190,1020,1322),30,fill=OR)
    lg=logo.copy(); lg.thumbnail((280,80)); d.rounded_rectangle((76,1206,376,1306),20,fill=CREAM); c.paste(lg,(76+(300-lg.width)//2,1206+(100-lg.height)//2),lg)
    d.text((410,1197),'Pedí por WhatsApp',font=med(28),fill=DARK); d.text((410,1229),'351 349 8646',font=bold(46),fill=DARK)
    d.text((410,1285),'Recta Martinoli 8791 · Córdoba',font=med(22),fill=DARK)
    return c
if __name__=='__main__':
    day=sys.argv[1] if len(sys.argv)>1 else datetime.date.today().isoformat()
    f=flyer(); f.save(f'{HERE}/{day}_regalo_honguitos.jpg',quality=95)
    fd.story(f,'NOVEDAD EN DIME').save(f'{HERE}/{day}_regalo_honguitos_estado.jpg',quality=95)
