#!/usr/bin/env python3
"""Draws assets/banner.png and assets/social-preview.png: the tile of the icons, one in the other through the colours of Avela.
Needs rsvg-convert, Pillow and the font Adwaita Sans."""
import io, os, re, subprocess
from PIL import Image, ImageDraw
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); MARK=re.search(r' d="([^"]+)"',open(R+'/assets/logo.svg').read())[1]
FAN=[('#5a3fd8','#4260ea'),('#2f6be6','#1f98e2'),('#1fa5dc','#17b8b4'),('#1fbf95','#6acb58'),('#f7cc2b','#ffa52e'),('#ff8f30','#fb5f38'),('#f2453b','#ee3560'),('#f6467f','#e53fa6'),('#d63fc0','#ac4ade'),('#8f48ea','#6a4af0'),('#5a3fd8','#4260ea')]
LOGO=[(0,'#5a52ee'),(.2,'#1f98e2'),(.4,'#1fbf95'),(.6,'#f7cc2b'),(.78,'#ff8330'),(1,'#f23f66')]
ROW=[('Colour','places/folder'),('Light','apps/firefox'),('Dark','apps/steam'),('Glass','apps/discord'),('Paper','apps/blender'),('Line','apps/org.kde.dolphin')]
def nest(right,top,big,small):
    d=o=''
    for i,(c0,c1) in enumerate(FAN):
        t=i/(len(FAN)-1); s=big*(small/big)**t
        d+=f'<linearGradient id="f{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient>'
        o+=f'<rect x="{right-s:.1f}" y="{top}" width="{s:.1f}" height="{s:.1f}" rx="{s*.24:.1f}" fill="url(#f{i})"/>'
    return d,o
def make(out,w,h,f,logo,tx,ty,big,small,icons,r):
    d,o=nest(*f); x,y,s=logo; stops=''.join(f'<stop offset="{a}" stop-color="{c}"/>' for a,c in LOGO)
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><defs>{d}<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="24" y1="170" x2="216" y2="120">{stops}</linearGradient></defs><rect width="{w}" height="{h}" fill="#12121b"/>{o}
<path transform="translate({x} {y}) scale({s})" fill="url(#g)" d="{MARK}"/>
<text x="{tx}" y="{ty}" font-family="Adwaita Sans" font-size="{big}" letter-spacing="{-big*.025}" fill="#fff"><tspan font-weight="700">Avela</tspan><tspan font-weight="300" fill="#e9e9f2" dx="{big*.22}">Icons</tspan></text>
<text x="{tx+big*.04}" y="{ty+small*1.95}" font-family="Adwaita Sans" font-size="{small}" fill="#c9cbd8">Six looks for your Linux desktop.</text></svg>'''
    im=Image.open(io.BytesIO(subprocess.run(['rsvg-convert','-w',str(w),'-h',str(h)],input=svg.encode(),capture_output=True,check=True).stdout)).convert('RGB')
    n,left,top,step=icons
    for i,(t,p) in enumerate(ROW):
        q=Image.open(f'{R}/themes/Avela-{t}/192x192/{p}.png').convert('RGBA'); q=q.convert('RGBa').resize((n,n),Image.LANCZOS).convert('RGBA') if n!=192 else q; im.paste(q,(left+i*step,top),q)
    if r: m=Image.new('L',(w*4,h*4)); ImageDraw.Draw(m).rounded_rectangle((0,0,w*4-1,h*4-1),r*4,fill=255); im.putalpha(m.resize((w,h),Image.LANCZOS))
    im.save(out,optimize=True)
if __name__=='__main__':
    make(R+'/assets/banner.png',2560,720,(2780,-90,1160,330),(170,110,1.42),540,296,176,58,(132,546,470,162),56)
    make(R+'/assets/social-preview.png',1280,640,(1600,-215,735,368),(64,140,.8),272,246,84,29,(78,278,368,94),0)
