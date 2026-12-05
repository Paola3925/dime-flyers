# "Así quedó": aplique de pared marco cuadrado negro con lámpara vintage (foto real de una clienta, 4/12). Flyer feed + estado + video 12 s con música.
import os,sys,subprocess,shutil
from PIL import Image, ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import flyers_deco as fd
from flyers_deco import bold,med,logo,BG,OR,CREAM
from flyer_casa_asi_quedo import music
R=fd.HERE+'/'; SRC=R+'assets/originales/2026-12-04_aplique_cuadrado_retocada.jpg'; DARK=(20,20,20)
def rmask(size,r=30):
    m=Image.new('L',size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,size[0]-1,size[1]-1),r,fill=255); return m
def flyer(foto):
    W,H=1080,1350; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    d.rectangle((60,60,150,66),fill=OR)
    d.text((60,82),'ASÍ QUEDÓ',font=bold(84),fill=(255,255,255))
    d.text((62,190),'Un detalle que cambia la pared, en casa de una clienta',font=med(30),fill=(215,215,215))
    pw,ph=960,720; h=int(foto.width*ph/pw); y0=110
    c.paste(foto.crop((0,y0,foto.width,y0+h)).resize((pw,ph),Image.LANCZOS),(60,250),rmask((pw,ph)))
    d.rounded_rectangle((60,990,1020,1160),28,fill=CREAM)
    d.text((90,1008),'Aplique de pared',font=bold(40),fill=DARK)
    d.text((90,1060),'marco cuadrado negro + lámpara vintage',font=med(28),fill=(90,90,90))
    d.text((90,1104),'¿Te gusta para tu casa? Consultanos.',font=bold(26),fill=(222,118,10))
    d.rounded_rectangle((60,1186,1020,1316),30,fill=OR)
    lg=logo.copy(); lg.thumbnail((280,76)); d.rounded_rectangle((76,1200,376,1302),20,fill=CREAM); c.paste(lg,(76+(300-lg.width)//2,1200+(102-lg.height)//2),lg)
    d.text((415,1196),'Pedí por WhatsApp',font=med(30),fill=DARK); d.text((415,1230),'351 349 8646',font=bold(48),fill=DARK)
    d.text((415,1284),'Recta Martinoli 8791 · Córdoba',font=med(22),fill=DARK)
    return c
def video(foto,estado,out):
    TMP='/tmp/vapl'; shutil.rmtree(TMP,ignore_errors=True); os.makedirs(TMP); W,H=1080,1920; n=0
    def put(im):
        nonlocal n; im.save(f'{TMP}/f{n:04d}.jpg',quality=90); n+=1
    def frame(z,a):
        r=max(W/foto.width,H/foto.height)*z; im=foto.resize((int(foto.width*r)+1,int(foto.height*r)+1),Image.LANCZOS)
        x=(im.width-W)//2; y=int((im.height-H)*0.3); c=im.crop((x,y,x+W,y+H)).convert('RGBA')
        ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov); A=int(255*a)
        d.rectangle((0,1500,W,H),fill=(20,20,20,int(200*a))); d.rectangle((60,1550,150,1556),fill=OR+(A,))
        d.text((60,1575),'ASÍ QUEDÓ',font=bold(96),fill=(255,255,255,A)); d.text((62,1700),'Aplique de pared · Dime',font=med(40),fill=OR+(A,))
        return Image.alpha_composite(c,ov).convert('RGB')
    for i in range(195): put(frame(1.0+0.12*i/195,min(1,max(0,(i-20)/20))))
    last=frame(1.12,1)
    for i in range(15): put(Image.blend(last,estado,(i+1)/15))
    for i in range(360-n): put(estado)
    music(TMP+'/m.wav',12.0)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',TMP+'/f%04d.jpg','-i',TMP+'/m.wav',
     '-c:v','libx264','-preset','veryfast','-crf','22','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',out],check=True)
if __name__=='__main__':
    day=sys.argv[1] if len(sys.argv)>1 else '2026-12-04'
    foto=Image.open(SRC).convert('RGB'); f=flyer(foto); f.save(f'{R}{day}_aplique_cuadrado.jpg',quality=95)
    e=fd.story(f,'TRABAJOS CON DIME'); e.save(f'{R}{day}_aplique_cuadrado_estado.jpg',quality=95)
    video(foto,e,f'{R}{day}_aplique_cuadrado.mp4')
