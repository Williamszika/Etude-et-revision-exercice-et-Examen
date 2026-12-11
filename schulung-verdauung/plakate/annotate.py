from PIL import Image, ImageDraw, ImageFont
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def annotate(src, out, left, right, ml=430, mr=470, size=30):
    im=Image.open(src).convert('RGB'); W,H=im.size
    c=Image.new('RGB',(W+ml+mr,H+40),'white'); c.paste(im,(ml,20)); d=ImageDraw.Draw(c)
    fb=ImageFont.truetype(B,size); fr=ImageFont.truetype(R,int(size*.8))
    def lab(items, side):
        items=sorted(items,key=lambda t:t[2][1])
        n=len(items); ys=[]
        for i,(de,lat,(x,y)) in enumerate(items):
            ty=max(30+i*0, y+20)
            ys.append(ty)
        # spread to avoid overlap
        gap=size*2.3
        for i in range(1,n):
            if ys[i]-ys[i-1]<gap: ys[i]=ys[i-1]+gap
        over=ys[-1]+size*2-(H+30) if ys else 0
        if over>0: ys=[v-over for v in ys]
        for i in range(n-2,-1,-1):
            if ys[i+1]-ys[i]<gap: ys[i]=ys[i+1]-gap
        for (de,lat,(x,y)),ty in zip(items,ys):
            px,py=x+ml,y+20
            if side=='L':
                tx=15; ex=ml-15
                tw=max(d.textlength(de,font=fb), d.textlength(lat,font=fr) if lat else 0)
                ax=tx+tw+8
            else:
                tx=ml+W+15; ex=tx-8; ax=ex
            ly=ty+size*0.55
            d.line([(ax if side=='L' else ax,ly),(px,py)],fill=(255,255,255),width=7)
            d.line([(ax,ly),(px,py)],fill=(25,25,30),width=3)
            d.ellipse([px-8,py-8,px+8,py+8],fill=(25,25,30),outline='white',width=3)
            d.text((tx,ty),de,font=fb,fill=(25,25,30))
            if lat: d.text((tx,ty+size*1.05),lat,font=fr,fill=(110,110,110))
    lab(left,'L'); lab(right,'R'); c.save(out); print(out,c.size)
