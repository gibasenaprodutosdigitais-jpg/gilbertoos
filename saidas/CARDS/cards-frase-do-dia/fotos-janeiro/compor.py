import sys
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageChops
import numpy as np
def fundo(w,h,cor_c,cor_b):
    y=np.linspace(0,1,h)[:,None]; x=np.linspace(-1,1,w)[None,:]
    c=np.array(cor_c,float); b=np.array(cor_b,float)
    r=np.clip(np.sqrt((x*0.9)**2+((y-0.38)*1.25)**2),0,1)[...,None]
    img=c*(1-r)+b*r
    return Image.fromarray(img.astype('uint8'))
def clarear(im,gama=0.82,cont=1.04,sat=1.03):
    a=np.asarray(im.convert('RGB'),float)/255; a=a**gama
    out=Image.fromarray((a*255).astype('uint8'))
    out=ImageEnhance.Contrast(out).enhance(cont); return ImageEnhance.Color(out).enhance(sat)
def compor(recorte,saida,cor_c,cor_b,W=1333,H=2000):
    rc=Image.open(recorte).convert('RGBA'); w,h=rc.size
    bg=fundo(W,H,cor_c,cor_b).convert('RGBA')
    alpha=rc.split()[3]
    sombra=Image.new('RGBA',(W,H),(0,0,0,0)); sh=Image.new('RGBA',rc.size,(0,0,0,90)); sh.putalpha(alpha.point(lambda v:v*0.35))
    sombra.paste(sh,((W-w)//2+18,H-h+10),sh); sombra=sombra.filter(ImageFilter.GaussianBlur(28))
    bg=Image.alpha_composite(bg,sombra)
    pessoa=clarear(rc.convert('RGB')).convert('RGBA'); pessoa.putalpha(alpha.filter(ImageFilter.GaussianBlur(0.8)))
    bg.alpha_composite(pessoa,((W-w)//2,H-h))
    bg.convert('RGB').save(saida,quality=92)
if __name__=='__main__':
    h=lambda s: tuple(int(s[i:i+2],16) for i in (1,3,5))
    compor(sys.argv[1],sys.argv[2],h(sys.argv[3]),h(sys.argv[4]))
