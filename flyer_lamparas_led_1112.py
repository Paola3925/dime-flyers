# Flyer lámparas LED (pedido de Paola 10/12): precios del sistema de Fidel, verificados por ella; no se cotejan con la tienda.
# Fotos recortadas del flyer de la PC 2026-12-10_candil_lo_mas_vendido_estado.jpg.
from PIL import Image, ImageDraw
from flyers_deco import story, HERE, A, bold, med, logo, OR, CREAM, BG
src = Image.open(HERE+'/2026-12-10_candil_lo_mas_vendido_estado.jpg').convert('RGB')
ITEMS = [  # (x, y en el original, nombre, detalle, precio)
    (70, 400, 'Dicroica LED GU10 7 W', 'Ángulo abierto, luz cálida', '$2.537,47'),
    (560, 400, 'Bipin LED G9 5,5 W', '', '$4.082,50'),
    (70, 793, 'LED AR111 12 W', '', '$8.328,53'),
    (560, 793, 'Lámpara LED E27 9 W', '', '$2.689,71'),
    (70, 1186, 'Filamento LED gota 4 W', 'Ámbar', '$3.569,37'),
    (560, 1186, 'Embutido Werner', 'No incluye lámpara', '$4.476,61'),
]
def photo(x, y, w=470, h=188):
    im = src.crop((x+30, y+6, x+420, y+244))
    im = im.resize((round(im.width*h/im.height), h), Image.LANCZOS)
    c = Image.new('RGB', (w, h)); off = (w-im.width)//2
    c.paste(im.crop((0,0,1,h)).resize((off,h)), (0,0))
    c.paste(im.crop((im.width-1,0,im.width,h)).resize((w-off-im.width,h)), (off+im.width,0))
    c.paste(im, (off,0)); return c
c = Image.new('RGB', (1080,1350), BG); d = ImageDraw.Draw(c)
d.rectangle((60,40,150,46), fill=OR)
d.text((60,56), 'LÁMPARAS LED', font=bold(86), fill=(255,255,255))
d.text((62,172), 'Para renovar la luz de tu casa', font=med(34), fill=(210,210,210))
for i,(x,y,n,s,p) in enumerate(ITEMS):
    card = Image.new('RGB', (470,298), CREAM); cd = ImageDraw.Draw(card)
    card.paste(photo(x,y), (0,0))
    cd.text((22,194), n, font=bold(28), fill=(20,20,20))
    if s: cd.text((22,230), s, font=med(19), fill=(110,110,110))
    cd.text((22,250), p, font=bold(32), fill=(215,115,15))
    m = Image.new('L', (470,298), 0); ImageDraw.Draw(m).rounded_rectangle((0,0,469,297), 28, fill=255)
    c.paste(card, (60+(i%2)*490, 232+(i//2)*312), m)
t = 'Descuento especial pagando en efectivo'
d.text(((1080-d.textlength(t,font=med(30)))/2, 1160), t, font=med(30), fill=(255,255,255))
d.rounded_rectangle((60,1206,1020,1336), 30, fill=OR)
d.rounded_rectangle((78,1218,378,1324), 20, fill=CREAM)
lg = logo.copy(); lg.thumbnail((290,80)); c.paste(lg, (78+(300-lg.width)//2, 1218+(106-lg.height)//2), lg)
d.text((408,1210), 'Pedí por WhatsApp', font=med(26), fill=(20,20,20))
d.text((408,1240), '351 349 8646', font=bold(46), fill=(20,20,20))
d.text((408,1297), 'Recta Martinoli 8791 · Córdoba', font=med(22), fill=(20,20,20))
c.save(HERE+'/2026-12-11_lamparas_led.jpg', quality=94)
story(c).save(HERE+'/2026-12-11_lamparas_led_estado.jpg', quality=94)
