# Flyer "para el finde / para regalar": veladores infantiles $22.000 c/u (tienda ids 99-103).
# Uso: python3 flyer_regalo_infantiles.py [AAAA-MM-DD]
import os,sys,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import flyers_deco as fd
from flyers_deco import bold,med,logo,BG,OR,CREAM
HERE=fd.HERE; D=HERE+'/assets/infantiles/'
ITEMS=[('prod_conejo.jpg','Conejo','con overol'),('prod_chanchito.jpg','Chanchito','con hoja'),('prod_astronauta.jpg','Astronauta','con nube'),
       ('prod_osito.jpg','Osito','portaobjetos'),('prod_cajon.jpg','Velador','con bandeja')]
DARK=(20,20,20); GREY=(110,110,110)
def rmask(size,r=28):
    m=Image.new('L',size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,size[0]-1,size[1]-1),r,fill=255); return m
def flyer():
    W,H=1080,1350; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    d.rectangle((60,60,150,66),fill=OR)
    d.text((60,84),'REGALOS PARA',font=bold(76),fill=(255,255,255))
    d.text((60,166),'LOS MÁS CHICOS',font=bold(76),fill=OR)
    d.text((62,262),'Veladores infantiles para esta Navidad',font=med(34),fill=(215,215,215))
    cw,ch=300,400; ys=(330,760)
    def card(i,x,y):
        f,n,s=ITEMS[i]; cd=Image.new('RGB',(cw,ch),CREAM); ph=Image.open(D+f).convert('RGB')
        ph=fd.contain(ph,cw,250) if hasattr(fd,'contain') else ph
        if ph.size!=(cw,250):
            bgp=Image.new('RGB',(cw,250),(255,255,255)); r=min(cw/ph.width,250/ph.height); ph=ph.resize((int(ph.width*r),int(ph.height*r)),Image.LANCZOS)
            bgp.paste(ph,((cw-ph.width)//2,(250-ph.height)//2)); ph=bgp
        cd.paste(ph,(0,0)); cdd=ImageDraw.Draw(cd)
        cdd.text((20,262),n,font=bold(30),fill=DARK); cdd.text((20,300),s,font=med(22),fill=GREY)
        cdd.text((20,334),'$22.000',font=bold(42),fill=(222,118,10))
        c.paste(cd,(x,y),rmask(cd.size))
    for i in range(3): card(i,60+i*330,ys[0])
    for i in range(2): card(3+i,60+i*330,ys[1])
    # tarjeta promo
    x,y=720,ys[1]; d.rounded_rectangle((x,y,x+cw,y+ch),28,fill=OR)
    for k,(t,fn) in enumerate([('Pagando en',med(30)),('EFECTIVO',bold(46)),('tenés',med(30)),('descuento',bold(40)),('especial',bold(40))]):
        tw=d.textlength(t,font=fn); d.text((x+(cw-tw)/2,y+52+k*62),t,font=fn,fill=DARK)
    d.rounded_rectangle((60,1186,1020,1316),30,fill=OR)
    lg=logo.copy(); lg.thumbnail((280,76)); d.rounded_rectangle((76,1200,376,1302),20,fill=CREAM); c.paste(lg,(76+(300-lg.width)//2,1200+(102-lg.height)//2),lg)
    d.text((415,1196),'Pedí por WhatsApp',font=med(30),fill=DARK); d.text((415,1230),'351 349 8646',font=bold(48),fill=DARK)
    d.text((415,1284),'Recta Martinoli 8791 · Córdoba',font=med(22),fill=DARK)
    return c
if __name__=='__main__':
    day=sys.argv[1] if len(sys.argv)>1 else datetime.date.today().isoformat()
    f=flyer(); f.save(f'{HERE}/{day}_regalo_infantiles.jpg',quality=95)
    fd.story(f,'PARA REGALAR ESTE FINDE').save(f'{HERE}/{day}_regalo_infantiles_estado.jpg',quality=95)
