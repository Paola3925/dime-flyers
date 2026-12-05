# "Así quedó" una casa iluminada con Dime (fotos reales de Diego, 4/12): flyer feed + estado + video 13 s con música.
import os,sys,wave,subprocess,shutil
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import flyers_deco as fd
from flyers_deco import bold,med,logo,BG,OR,CREAM
R=fd.HERE+'/'; O=R+'assets/originales/2026-12-04_casa_%s_retocada.jpg'; DARK=(20,20,20)
FOTOS=[('dormitorio','Dormitorio'),('living','Living'),('pasillo','Pasillo'),('bano','Baño')]
def rmask(size,r=26):
    m=Image.new('L',size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,size[0]-1,size[1]-1),r,fill=255); return m
def cover_a(img,w,h,ay):
    img=img.convert('RGB'); r=max(w/img.width,h/img.height); img=img.resize((int(img.width*r)+1,int(img.height*r)+1),Image.LANCZOS)
    x=(img.width-w)//2; y=int((img.height-h)*ay); return img.crop((x,y,x+w,y+h))
def chip(d,x,y,t):
    f=bold(28); w=d.textlength(t,font=f); d.rounded_rectangle((x,y,x+w+36,y+50),25,fill=OR); d.text((x+18,y+7),t,font=f,fill=DARK)
def flyer():
    W,H=1080,1350; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    d.rectangle((60,60,150,66),fill=OR)
    d.text((60,82),'ASÍ QUEDÓ',font=bold(84),fill=(255,255,255))
    d.text((62,190),'Una casa iluminada con Dime, ambiente por ambiente',font=med(30),fill=(215,215,215))
    pos=[(60,250),(550,250),(60,710),(550,710)]
    for (k,lab),(x,y) in zip(FOTOS,pos):
        ph=cover_a(Image.open(O%k),470,440,0.0 if k=='pasillo' else 0.5); c.paste(ph,(x,y),rmask((470,440))); chip(d,x+16,y+374,lab)
    d.text((62,1170-10),'¿Querés renovar la luz de tu casa? Te asesoramos.',font=bold(28),fill=OR)
    d.rounded_rectangle((60,1206,1020,1326),30,fill=OR)
    lg=logo.copy(); lg.thumbnail((270,70)); d.rounded_rectangle((76,1218,366,1314),20,fill=CREAM); c.paste(lg,(76+(290-lg.width)//2,1218+(96-lg.height)//2),lg)
    d.text((405,1214),'Pedí por WhatsApp',font=med(28),fill=DARK); d.text((405,1244),'351 349 8646',font=bold(44),fill=DARK)
    d.text((405,1294),'Recta Martinoli 8791 · Córdoba',font=med(22),fill=DARK)
    return c
def music(path,dur):
    sr=44100; t=np.arange(int(sr*dur))/sr; y=np.zeros_like(t); beat=60/85; bar=beat*4
    chords=[[220.0,261.63,329.63],[174.61,220.0,261.63],[261.63,329.63,392.0],[196.0,246.94,293.66]]
    for k in range(int(dur/bar)+1):
        s=int(k*bar*sr); L=min(int(bar*sr),len(y)-s)
        if L<=0: break
        tt=np.arange(L)/sr; env=np.minimum(1,tt/0.15)*np.exp(-0.6*tt)
        for f in chords[k%4]: y[s:s+L]+=0.12*np.sin(2*np.pi*f*tt)*env+0.04*np.sin(2*np.pi*2*f*tt)*env
    rng=np.random.default_rng(1)
    for b in range(int(dur/beat)+1):
        s=int(b*beat*sr)
        if b%2==0:
            L=min(int(0.25*sr),len(y)-s)
            if L>0: tt=np.arange(L)/sr; y[s:s+L]+=0.5*np.sin(2*np.pi*(60+60*np.exp(-30*tt))*tt)*np.exp(-12*tt)
        for off in (0,beat/2):
            s2=int((b*beat+off)*sr); L=min(int(0.05*sr),len(y)-s2)
            if L>0: y[s2:s2+L]+=0.05*rng.standard_normal(L)*np.exp(-80*np.arange(L)/sr)
    y*=np.minimum(1,t/0.5)*np.minimum(1,(dur-t)/1.2)
    w=wave.open(path,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((y/np.abs(y).max()*0.7*32767).astype(np.int16).tobytes()); w.close()
def video(estado,out):
    TMP='/tmp/vcasa'; shutil.rmtree(TMP,ignore_errors=True); os.makedirs(TMP); FPS=30; W,H=1080,1920; n=0
    def put(im):
        nonlocal n; im.save(f'{TMP}/f{n:04d}.jpg',quality=90); n+=1
    def frame(k,lab,z,first):
        im=Image.open(O%k).convert('RGB'); r=max(W/im.width,H/im.height)*z
        im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS); x=(im.width-W)//2; y=(im.height-H)//2
        c=im.crop((x,y,x+W,y+H)).convert('RGBA'); ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
        d.rectangle((0,1520,W,H),fill=(20,20,20,200))
        d.rectangle((60,1560,150,1566),fill=OR); d.text((60,1585),'ASÍ QUEDÓ' if first else lab.upper(),font=bold(90),fill=(255,255,255))
        d.text((62,1705),'Iluminación con Dime · '+lab if first else 'Iluminación con Dime',font=med(40),fill=OR)
        return Image.alpha_composite(c,ov).convert('RGB')
    prev=None
    for j,(k,lab) in enumerate(FOTOS):
        frames=[frame(k,lab,1.0+0.08*i/66,j==0) for i in range(0,66,1)]
        if prev is not None:
            for i in range(9): put(Image.blend(prev,frames[0],(i+1)/9))
        for f in frames: put(f)
        prev=frames[-1]
    for i in range(12): put(Image.blend(prev,estado,(i+1)/12))
    for i in range(390-n): put(estado)
    music(TMP+'/m.wav',13.0)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',TMP+'/f%04d.jpg','-i',TMP+'/m.wav',
     '-c:v','libx264','-preset','veryfast','-crf','22','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',out],check=True)
if __name__=='__main__':
    day=sys.argv[1] if len(sys.argv)>1 else '2026-12-04'
    f=flyer(); f.save(f'{R}{day}_casa_asi_quedo.jpg',quality=95)
    e=fd.story(f,'TRABAJOS CON DIME'); e.save(f'{R}{day}_casa_asi_quedo_estado.jpg',quality=95)
    video(e,f'{R}{day}_casa_asi_quedo.mp4')
