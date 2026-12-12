from PIL import Image, ImageDraw, ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',1) if False else None
import glob
def ann(src,out,pts,base=800,r=None,crop=None):
    im=Image.open(src).convert('RGB'); f=im.width/base
    d=ImageDraw.Draw(im); R=r or int(26*f/2.3*2.3/ (f/2.3) ) if False else int(im.width/38)
    font=ImageFont.truetype(glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)[0],int(R*1.25))
    for n,(x,y) in enumerate(pts,1):
        X,Y=x*f,y*f
        d.ellipse([X-R,Y-R,X+R,Y+R],fill=(30,80,170),outline='white',width=max(3,R//6))
        t=str(n); w=d.textlength(t,font=font); d.text((X-w/2,Y-R*0.78),t,fill='white',font=font)
    if crop: im=im.crop([int(c*f) for c in crop])
    im.save(out)
ann('img-2-s5-1.png','magen_nr.png',[(460,75),(505,150),(655,110),(610,300),(380,445),(245,355),(160,465)],crop=(120,20,800,560))
ann('img-3-s9-1.png','dickdarm_nr.png',[(165,440),(262,500),(150,310),(150,125),(400,175),(650,70),(660,330),(430,470),(410,655)])
ann('img-4-s5-1.png','pankreas_nr.png',[(240,455),(380,285),(640,210),(455,195),(118,200),(70,400),(52,275)])
ann('img-4-s6-1.png','leber_nr.png',[(185,360),(535,297),(445,305),(462,420),(290,478),(190,178)],crop=(90,90,700,560))
