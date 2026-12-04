# Video 12 s para estado de WhatsApp / historia / TikTok: "Así quedó" la barbería (barral 1,70 m + dicroicas LED), con música sintetizada sin derechos.
import os,sys,wave,subprocess,shutil
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import flyers_deco as fd
from flyers_deco import bold,med,BG,OR
R=fd.HERE+'/'; TMP='/tmp/vbarb'; FPS=30; W,H=1080,1920
shutil.rmtree(TMP,ignore_errors=True); os.makedirs(TMP)
foto=Image.open(R+'assets/originales/2026-12-04_barberia_barral_retocada.jpg').convert('RGB')
flyer=Image.open(R+'2026-12-04_barberia_barral_estado.jpg').convert('RGB')
n=0
def put(img):
    global n; img.save(f'{TMP}/f{n:04d}.jpg',quality=92); n+=1
def photo_frame(z,txt_alpha):
    r=max(W/foto.width,H/foto.height)*z; im=foto.resize((int(foto.width*r)+1,int(foto.height*r)+1),Image.LANCZOS)
    x=(im.width-W)//2; y=int((im.height-H)*0.35); c=im.crop((x,y,x+W,y+H))
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    d.rectangle((0,1500,W,H),fill=(20,20,20,int(200*txt_alpha)))
    a=int(255*txt_alpha)
    d.rectangle((60,1550,150,1556),fill=OR+(a,))
    d.text((60,1575),'ASÍ QUEDÓ',font=bold(96),fill=(255,255,255,a))
    d.text((62,1700),'Barral 1,70 m + dicroicas LED · Dime',font=med(40),fill=OR+(a,))
    return Image.alpha_composite(c.convert('RGBA'),ov).convert('RGB')
# 0-6,5 s: foto con zoom lento y texto que aparece
for i in range(195): put(photo_frame(1.0+0.10*i/195,min(1,max(0,(i-20)/20))))
# fundido a flyer 0,5 s
last=photo_frame(1.10,1)
for i in range(15): put(Image.blend(last,flyer,(i+1)/15))
for i in range(360-n): put(flyer)
# música: base lo-fi tranquila (acordes suaves + bombo y hi-hat), sintetizada, 85 bpm
sr=44100; dur=12.0; t=np.arange(int(sr*dur))/sr; y=np.zeros_like(t)
beat=60/85; bar=beat*4
chords=[[220.0,261.63,329.63],[174.61,220.0,261.63],[261.63,329.63,392.0],[196.0,246.94,293.66]]  # Am F C G
for k in range(int(dur/bar)+1):
    s=int(k*bar*sr); L=min(int(bar*sr),len(y)-s)
    if L<=0: break
    tt=np.arange(L)/sr; env=np.minimum(1,tt/0.15)*np.exp(-0.6*tt)
    for f in chords[k%4]: y[s:s+L]+=0.12*np.sin(2*np.pi*f*tt)*env+0.04*np.sin(2*np.pi*2*f*tt)*env
for b in range(int(dur/beat)+1):
    s=int(b*beat*sr)
    if b%2==0:  # bombo
        L=min(int(0.25*sr),len(y)-s)
        if L>0: tt=np.arange(L)/sr; y[s:s+L]+=0.5*np.sin(2*np.pi*(60+60*np.exp(-30*tt))*tt)*np.exp(-12*tt)
    for off in (0,beat/2):  # hi-hat
        s2=int((b*beat+off)*sr); L=min(int(0.05*sr),len(y)-s2)
        if L>0: y[s2:s2+L]+=0.05*np.random.randn(L)*np.exp(-80*np.arange(L)/sr)
y*=np.minimum(1,t/0.5)*np.minimum(1,(dur-t)/1.2)
w=wave.open(TMP+'/m.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((y/np.abs(y).max()*0.7*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',TMP+'/f%04d.jpg','-i',TMP+'/m.wav',
 '-c:v','libx264','-preset','veryfast','-crf','22','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',
 R+'2026-12-04_barberia_barral.mp4'],check=True)
