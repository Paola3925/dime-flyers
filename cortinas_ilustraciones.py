# Ilustraciones de cortinas de luces para la tienda (30/11), dibujadas con PIL a partir de la descripción. Salida: assets/deco/ilus_*.png
import random,math,os
from PIL import Image,ImageDraw,ImageFilter,ImageChops
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets','deco'); S=1000
def bg():
    im=Image.new('RGB',(S,S)); d=ImageDraw.Draw(im)
    for y in range(S): c=int(16+18*y/S); d.line((0,y,S,y),fill=(c,c+2,c+8))
    d.rectangle((0,int(S*0.9),S,S),fill=(24,22,26)); return im
def finish(wire,glow,core,name,k=0.5,box=(0,0,S,S)):
    glow=glow.point(lambda v:int(v*k))
    base=bg().convert('RGBA'); w=wire.convert('RGBA'); base.alpha_composite(w)
    g1=glow.filter(ImageFilter.GaussianBlur(14)); g2=glow.filter(ImageFilter.GaussianBlur(40))
    out=ImageChops.add(ImageChops.add(base.convert('RGB'),g1.convert('RGB')),g2.convert('RGB'))
    out=ImageChops.add(out,core.convert('RGB')).crop(box); out.save(f'{OUT}/ilus_{name}.png')
def layers(): return Image.new('RGBA',(S,S),(0,0,0,0)),Image.new('RGB',(S,S),(0,0,0)),Image.new('RGB',(S,S),(0,0,0))
WARM=(255,196,96); CORE=(255,244,214)
def strand(wd,gd,cd,x,y0,y1,step,wire_col,led=WARM,jit=0.0,r=5):
    wd.line((x,y0,x,y1),fill=wire_col,width=2); y=y0+step*0.6
    while y<y1:
        yy=y+random.uniform(-jit,jit); gd.ellipse((x-r*1.6,yy-r*1.6,x+r*1.6,yy+r*1.6),fill=led); cd.ellipse((x-r*.6,yy-r*.6,x+r*.6,yy+r*.6),fill=CORE) if False else cd_draw(cd,x,yy,r); y+=step
def cd_draw(cd,x,y,r): cd.ellipse((x-r*.55,y-r*.55,x+r*.55,y+r*.55),fill=CORE)
def rail(wd,x0,x1,y):
    wd.rounded_rectangle((x0-10,y-8,x1+10,y+4),4,fill=(90,80,70,255)); wd.line((x0-10,y-8,x1+10,y-8),fill=(140,126,110,255),width=2)
def a_tiras():  # 4 m x 0,60 m
    random.seed(1); w,g,c=layers(); wd,gd,cd=ImageDraw.Draw(w),ImageDraw.Draw(g),ImageDraw.Draw(c); x0,x1=60,940; y0=330
    rail(wd,x0,x1,y0)
    n=0
    for x in range(x0,x1+1,18):
        L=132+random.randint(-6,6); strand_(wd,gd,cd,x,y0,y0+L,26)
    finish(w,g,c,'cortina_4m_tiras',0.55,(0,84,1000,709))
def strand_(wd,gd,cd,x,y0,y1,step,wire=(200,190,170,200),led=WARM,r=5,jit=0):
    wd.line((x,y0,x,y1),fill=wire,width=2); y=y0+step*0.7
    while y<=y1+1:
        gd.ellipse((x-r*1.7,y-r*1.7,x+r*1.7,y+r*1.7),fill=led); cd_draw(cd,x,y,r*1.2); y+=step
def b_solar3x3():
    random.seed(2); w,g,c=layers(); wd,gd,cd=ImageDraw.Draw(w),ImageDraw.Draw(g),ImageDraw.Draw(c); x0,x1,y0=95,905,120
    rail(wd,x0,x1,y0)
    for x in range(x0,x1+1,20): strand_(wd,gd,cd,x,y0,y0+810,24,wire=(210,205,190,170),r=4.6)
    # panel solar
    px,py=x1-120,y0-92; wd.rounded_rectangle((px,py,px+150,py+80),6,fill=(26,40,74,255),outline=(160,170,190,255),width=3)
    for i in range(1,5): wd.line((px+i*30,py+3,px+i*30,py+77),fill=(90,110,150,255),width=1)
    for j in (1,2): wd.line((px+3,py+j*27,px+147,py+j*27),fill=(90,110,150,255),width=1)
    wd.line((px+10,py+80,px+10,y0-8),fill=(120,120,120,255),width=3)
    finish(w,g,c,'cortina_solar_3x3_recargable',0.3,(40,30,960,950))
def c_alambre():
    random.seed(3); w,g,c=layers(); wd,gd,cd=ImageDraw.Draw(w),ImageDraw.Draw(g),ImageDraw.Draw(c); x0,x1,y0=95,905,140
    wd.rounded_rectangle((x0-30,y0-14,x1+30,y0-4),5,fill=(120,100,80,255))
    for k in range(10):
        x=x0+k*(x1-x0)/9
        wd.arc((x-9,y0-34,x+9,y0-6),200,340,fill=(210,210,210,255),width=3)  # gancho
        wd.line((x,y0-4,x,y0+800),fill=(214,150,80,255),width=2)
        y=y0+30
        while y<y0+800:
            gd.ellipse((x-9,y-9,x+9,y+9),fill=WARM); cd_draw(cd,x,y,6); y+=33+random.randint(-3,3)
    finish(w,g,c,'cortina_solar_3x3_alambre',0.7,(40,40,960,960))
def d_cascada():
    random.seed(4); w,g,c=layers(); wd,gd,cd=ImageDraw.Draw(w),ImageDraw.Draw(g),ImageDraw.Draw(c); x0,x1,y0=60,940,200
    rail(wd,x0,x1,y0)
    for i,x in enumerate(range(x0,x1+1,22)):
        L=330+int(240*(0.5+0.5*math.sin(i*0.55)))+random.randint(-20,20)
        strand_(wd,gd,cd,x,y0,y0+L,27,wire=(220,214,200,200),r=4.8,led=(255,214,150))
    finish(w,g,c,'cascada_4m',0.35,(0,160,1000,785))
def e_16tiras():
    random.seed(5); w,g,c=layers(); wd,gd,cd=ImageDraw.Draw(w),ImageDraw.Draw(g),ImageDraw.Draw(c); x0,x1,y0=95,905,120
    rail(wd,x0,x1,y0)
    for k in range(16):
        x=x0+k*(x1-x0)/15; strand_(wd,gd,cd,x,y0,y0+810,25,wire=(214,206,190,190),r=5.4)
    wd.line((x1,y0-2,x1+40,y0-60),fill=(230,230,230,255),width=3); wd.rounded_rectangle((x1+25,y0-90,x1+70,y0-55),5,fill=(235,235,235,255))
    finish(w,g,c,'cortina_3x3_16tiras',0.3,(40,20,960,940))
for f in (a_tiras,b_solar3x3,c_alambre,d_cascada,e_16tiras): f()
