# SPDX-FileCopyrightText: 2026 Smech <smech@smech.xyz>
# SPDX-License-Identifier: CC-BY-SA-4.0
# Draws the terminal logo from the picture: line.py ROWS THRESHOLD PICTURE OUTDIR (used: 20 80)
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SOURCE, B = sys.argv[3], sys.argv[4].rstrip("/") + "/"   # picture, output folder
src = Image.open(SOURCE).convert("RGBA")
white = Image.new("RGBA", src.size, "white"); white.alpha_composite(src)
s = src.width/1932
im = white.convert("RGB").crop(tuple(int(v*s) for v in (790,776,1168,1156)))
im = im.resize((im.width*3, im.height*3), Image.LANCZOS)
CW, CH = 9, 19
H = int(sys.argv[1]); W = round(H*CH*im.width/im.height/CW)
size = (W*CW, H*CH)
thr = int(sys.argv[2])
mask = im.convert("L").point(lambda v: 255 if v < thr else 0).filter(ImageFilter.MaxFilter(3)).resize(size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6))
colim = im.resize(size, Image.LANCZOS)
font = ImageFont.truetype("consola.ttf", 17)
SET = " .,-_`'\"~^|/\\()<>vygqpbdPYTLJF[]=+:;7jlr!@MWNRg"
glyphs=[]
for ch in SET:
    g = Image.new("L",(CW,CH),0); ImageDraw.Draw(g).text((0,1), ch, font=font, fill=255)
    g = g.filter(ImageFilter.GaussianBlur(1.6))
    glyphs.append((ch, [v/255 for v in g.tobytes()]))
m = max(max(g) for _,g in glyphs)
glyphs=[(c,[v/m for v in g]) for c,g in glyphs]
rows=[]
for y in range(H):
    row=[]
    for x in range(W):
        box=(x*CW,y*CH,(x+1)*CW,(y+1)*CH)
        t=[v/255 for v in mask.crop(box).tobytes()]
        ch=min(glyphs, key=lambda g: sum((a-b)**2 for a,b in zip(g[1],t)))[0]
        if ch==" ": row.append((" ",None)); continue
        # colour of the painted area around the line
        near=(max(0,box[0]-CW),max(0,box[1]-4),min(size[0],box[2]+CW),min(size[1],box[3]+4))
        px=[p for p in colim.crop(near).getdata() if 70 < 0.3*p[0]+0.6*p[1]+0.1*p[2] < 235 and max(p)-min(p) > 70]
        if px:
            px.sort(key=sum); px=px[len(px)//3:]
            c=tuple(sum(p[i] for p in px)//len(px) for i in range(3))
        else: c=(214,137,38)
        row.append((ch,c))
    rows.append(row)
# arrows, typed by hand so both sides match exactly
L=["`@g_  ","  `@g_","    @@","  _g@\"","_g@\"  "]; R=["  _g@`","_g@`  ","@@    ","\"@g_  ","  \"@g_"]
top=(H-len(L))//2+1
out=[]; pv=Image.new("RGB",((W+16)*CW,H*CH),(12,12,12)); d=ImageDraw.Draw(pv)
for y,row in enumerate(rows):
    i=y-top
    a=(L[i] if 0<=i<len(L) else "").ljust(6); b=(R[i] if 0<=i<len(R) else "").ljust(6)
    W_=(255,255,255)
    cells=[(c,W_) for c in a]+[(" ",None)]+row+[(" ",None)]+[(c,W_) for c in b]
    line=""; last=None
    for x,(ch,c) in enumerate(cells):
        if ch!=" ":
            d.text((x*CW,y*CH+1),ch,font=font,fill=c)
            if c!=last: line+="\x1b[38;2;%d;%d;%dm"%c; last=c
        line+=ch
    out.append(line.rstrip()+"\x1b[0m")
open(B+"smix.txt","w",newline="\n").write("\n".join(out)+"\n")
pv.save(B + "preview.png"); print(W+14,H)
