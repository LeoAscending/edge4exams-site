"""Lemon8 carousel slides (1080x1440, 3:4) in Edge 4 Exams teal and gold."""
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'
def f(w,s): return ImageFont.truetype(F+{'b':'Inter-Black.otf','s':'Inter-Bold.otf','m':'Inter-SemiBold.otf','r':'Inter-Medium.otf'}[w],s)
TEAL,GOLD,CREAM,INK,MUTED,DEEP='#0f6e6e','#f5c542','#fbf6e9','#0f2a2a','#4b6363','#073f3f'
BLUE,ORANGE,YEL='#60A5FA','#FB923C','#FACC15'
W,H=1080,1440
OT={p:Image.open(f'/home/claude/videogen/otter-{p}.png').convert('RGBA') for p in ['wave','think','point','cheer']}
def wrap(d,t,font,maxw):
    out=[];
    for para in t.split('\n'):
        cur=''
        for w in para.split(' '):
            tr=(cur+' '+w).strip()
            if d.textlength(tr,font=font)<=maxw or not cur: cur=tr
            else: out.append(cur); cur=w
        out.append(cur)
    return out
def text(d,xy,t,font,fill,maxw=900,lh=1.25,center=False):
    x,y=xy
    for ln in wrap(d,t,font,maxw):
        lx = (W-d.textlength(ln,font=font))/2 if center else x
        d.text((lx,y),ln,font=font,fill=fill); y+=int(font.size*lh)
    return y
def base(bg=CREAM, band=True, n=None, total=5):
    im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
    if band:
        d.rectangle([0,0,W,120],fill=TEAL)
        d.text((60,38),'EDGE 4 EXAMS · PSLE MATH',font=f('s',36),fill=GOLD)
        if n: d.text((W-60-d.textlength(f'{n}/{total}',font=f('s',36)),38),f'{n}/{total}',font=f('s',36),fill='#d6ecec')
    return im,d
def otter(im,pose,x,y,w,circle=False):
    d=ImageDraw.Draw(im)
    if circle: d.ellipse([x-10,y-10,x+w+10,y+w+10],fill=CREAM,outline=GOLD,width=6)
    o=OT[pose].resize((w,w)); im.paste(o,(x,y),o)
def card(d,box,fill='#ffffff',r=36,outline='#e3dccb'):
    d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=3)
def seg(d,x,y,w,h,col,label,font):
    d.rectangle([x,y,x+w,y+h],fill=col,outline=INK,width=4)
    tw=d.textlength(label,font=font); d.text((x+(w-tw)/2,y+(h-font.size)/2-6),label,font=font,fill=INK)
def bracket(d,x0,x1,y,label,font,col=INK):
    d.line([x0,y,x0,y+24,x1,y+24,x1,y],fill=col,width=5)
    tw=d.textlength(label,font=font); d.text(((x0+x1)/2-tw/2,y+40),label,font=font,fill=col)
