from PIL import Image, ImageDraw, ImageFont
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def numbered(src,out,pts,r=30):
    im=Image.open(src).convert('RGB'); d=ImageDraw.Draw(im); f=ImageFont.truetype(B,int(r*1.15))
    for i,(x,y) in enumerate(pts,1):
        d.ellipse([x-r-4,y-r-4,x+r+4,y+r+4],fill='white')
        d.ellipse([x-r,y-r,x+r,y+r],fill=(30,80,170))
        d.text((x,y),str(i),font=f,fill='white',anchor='mm')
    im.save(out)
