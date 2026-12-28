#!/usr/bin/env python3
"""Draws the pictures of the README out of the themes. usage: tools/pictures.py <folder of avela-shell>      its wallpapers lie behind the icons
Needs Pillow and the font Adwaita Sans. Icons are only ever made smaller, never larger."""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
sys.dont_write_bytecode=True
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R)
import io, folders
WALL=sys.argv[1]+'/assets/wallpapers/avela-' if len(sys.argv)>1 else sys.exit(__doc__); OUT=R+'/docs/images/'
PACKS=[('Colour','waves',(0,.1)),('Light','ridges',(.2,.35)),('Dark','dunes',(.1,.3)),('Glass','waves',(1,.3)),('Paper','glass-dark',(0,.25)),('Line','ridges',(.6,.6))]
WORDS='places/folder places/folder-download places/user-home places/user-trash-full mimetypes/viewpdf devices/laptop apps/org.kde.dolphin apps/org.kde.konsole apps/avela-settings apps/firefox apps/thunderbird apps/spotify apps/steam apps/discord apps/vscode apps/blender apps/gimp apps/vlc'.split()
def icon(theme,name,n):
    im=Image.open(f'{R}/themes/Avela-{theme}/192x192/{name}.png').convert('RGBA'); return im.convert('RGBa').resize((n,n),Image.LANCZOS).convert('RGBA') if n!=192 else im
def wall(name,w,h,at,part=.62):
    im=Image.open(f'{WALL}{name}.jpg').convert('RGB'); x,y=(round(v*(1-part)*s) if v<=1 else v for v,s in zip(at,im.size)); cw=round(im.width*part); ch=round(cw*h/w); y=min(round(at[1]*im.height),im.height-ch); return im.crop((x,y,x+cw,y+ch)).resize((w,h),Image.LANCZOS)
def rounded(im,r=28):
    m=Image.new('L',(im.width*4,im.height*4)); ImageDraw.Draw(m).rounded_rectangle((0,0,m.width-1,m.height-1),r*4,fill=255); im=im.convert('RGB'); im.putalpha(m.resize(im.size,Image.LANCZOS)); return im
def font(n,w): f=ImageFont.truetype(subprocess.run(['fc-match','-f','%{file}','Adwaita Sans'],capture_output=True,text=True).stdout,n); f.set_variation_by_axes([14,w]); return f
def grid(im,theme,names,cols,n,left,top,dx,dy):
    for i,k in enumerate(names):
        q=icon(theme,k,n); im.paste(q,(left+i%cols*dx,top+i//cols*dy),q)
def save(im,name,**k): im.save(OUT+name,**k); print(name,im.size,os.path.getsize(OUT+name)//1000,'kB')
# one for each pack
for t,w,at in PACKS:
    im=wall(w,1200,640,at); grid(im,t,WORDS,6,128,86,64,180,192); save(rounded(im),f'{t.lower()}.webp',quality=93,method=6)
# what is in a pack: folders, settings, files, devices and programs side by side
ALL='''places/folder places/folder-documents places/folder-music places/folder-pictures places/folder-videos places/folder-git places/folder-games places/folder-cloud places/network-workgroup places/user-trash-full
categories/preferences-avela-look categories/preferences-avela-network categories/preferences-avela-bluetooth categories/preferences-avela-sound categories/preferences-avela-screen categories/preferences-avela-power categories/preferences-desktop-font categories/preferences-security categories/preferences-system-time categories/preferences-desktop-accessibility
mimetypes/viewpdf mimetypes/image mimetypes/audio-aac mimetypes/application-zip mimetypes/text-csv mimetypes/text-x-python mimetypes/text-javascript mimetypes/text-css mimetypes/font-otf mimetypes/x-office-presentation
devices/tv devices/laptop devices/phone devices/printer devices/input-keyboard devices/input-mouse devices/audio-headphones devices/camera-photo devices/drive-harddisk-root devices/drive-removable-media-usb
apps/firefox apps/google-chrome apps/telegram apps/whatsapp apps/libreoffice-writer apps/obs apps/krita apps/inkscape apps/unity apps/godot'''.split()
im=Image.new('RGB',(1600,850),'#1b1a26'); grid(im,'Colour',ALL,10,96,58,53,154,162); save(rounded(im),'kinds.png',optimize=True)
# every pack on a dark and on a light ground
im=Image.new('RGB',(1600,850),'#1b1a26'); d=ImageDraw.Draw(im); d.rectangle((900,0,1600,850),fill='#eeeeea')
for r,(t,_,_) in enumerate(PACKS):
    y=r*132+38; d.text((56,y+48),{'Colour':'Avela','Line':'Fine line'}.get(t,t),font=font(34,450),fill='#e9e9f2',anchor='lm')
    for x0 in (270,970): grid(im,t,'places/folder apps/firefox apps/steam mimetypes/viewpdf places/user-trash-full'.split(),5,96,x0,y,120,0)
save(rounded(im),'grounds.png',optimize=True)
# the colours a folder can have
im=Image.new('RGB',(1600,470),'#1b1a26')
for r,(k,t) in enumerate(folders.PACKS.items()):
    for i,x in enumerate(folders.COLOURS.values()):
        with open(f'{R}/themes/{t}/192x192/places/folder.png','rb') as f: q=Image.open(io.BytesIO(folders.turned(f.read(),x,k))).convert('RGBA').convert('RGBa').resize((104,104),Image.LANCZOS).convert('RGBA')
        im.paste(q,(52+i*139,45+r*138),q)
save(rounded(im),'folders.png',optimize=True)

# the six packs one after the other, for the top of the README; a GIF knows only clear or solid, so the corners are cut hard
films=[]
for t in ('colour','light','dark','glass','line','paper'):
    im=Image.open(OUT+t+'.webp').convert('RGBA').resize((1000,533),Image.LANCZOS); f=im.convert('RGB').quantize(255,dither=Image.Dither.FLOYDSTEINBERG)
    f.paste(255,mask=im.getchannel('A').point(lambda a:255*(a<128))); films.append(f)
save(films[0],'packs.gif',save_all=True,append_images=films[1:],duration=1800,loop=0,transparency=255,disposal=2,optimize=False)
