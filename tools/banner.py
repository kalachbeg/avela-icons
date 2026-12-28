#!/usr/bin/env python3
"""Draws assets/banner.png and assets/social-preview.png: the sign on blue folds, and the same two icons in all six packs on a shelf of glass, with a cat on it.
usage: tools/banner.py <folder of avela-shell>      its fonts and its cat are used. Needs rsvg-convert and ImageMagick."""
import base64, os, re, subprocess, sys, tempfile
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SHELL=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else sys.exit(__doc__); MARK=re.search(r' d="([^"]+)"',open(R+'/assets/logo.svg').read())[1]
PACKS=('Colour','Light','Dark','Glass','Paper','Line'); ROWS=('apps/firefox','places/user-trash-full')
def uri(f,*how): return 'data:image/png;base64,'+base64.b64encode(subprocess.run(['magick',f,*how,'png:-'],capture_output=True,check=True).stdout).decode()
def make(out,w,h,logo,big,line,shelf,size,step,cats,r):
    x,y,sw,sh=shelf; o=f'<rect x="{x}" y="{y+16}" width="{sw}" height="{sh}" rx="46" fill="#0b1450" opacity=".45" filter="url(#b)"/><rect x="{x}" y="{y}" width="{sw}" height="{sh}" rx="46" fill="#18236f" fill-opacity=".82"/><rect x="{x+1.5}" y="{y+1.5}" width="{sw-3}" height="{sh-3}" rx="44.500" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="3"/>'
    left=x+(sw-step*5-size)/2; gap=(sh-2*size)/3
    for j,n in enumerate(ROWS):
        for i,p in enumerate(PACKS): o+=f'<image x="{left+i*step:.1f}" y="{y+gap+j*(size+gap):.1f}" width="{size}" height="{size}" href="{uri(f"{R}/themes/Avela-{p}/192x192/{n}.png")}"/>'
    for name,frame,at,tall in cats: o+=f'<image x="{at}" y="{y-tall+tall/22:.1f}" width="{tall*204/144:.1f}" height="{tall}" href="{uri(f"{SHELL}/assets/pets/{name}.png","-crop",f"204x144+{204*frame}+0","+repage")}"/>'
    (lx,ly,ls),(bx,by,bs),(tx,ty,ts)=logo,big,line
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs><clipPath id="c"><rect width="{w}" height="{h}" rx="{r}"/></clipPath><filter id="b" x="-.2" y="-1" width="1.4" height="3"><feGaussianBlur stdDeviation="26"/></filter>
<linearGradient id="l" gradientUnits="userSpaceOnUse" x1="50" y1="30" x2="190" y2="215"><stop offset="0" stop-color="#4a6af0"/><stop offset="1" stop-color="#2639bd"/></linearGradient></defs>
<g clip-path="url(#c)"><image width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" href="{uri(R+'/assets/ground.webp')}"/>{o}<path transform="translate({lx} {ly}) scale({ls})" d="{MARK}" fill="url(#l)"/>
<g font-family="Bricolage Grotesque" fill="#141d5e"><text x="{bx}" y="{by}" font-size="{bs}" letter-spacing="{-bs*.028:.1f}"><tspan font-weight="700">Avela</tspan><tspan font-weight="400" dx="{bs*.2:.0f}">Icons</tspan></text><text x="{tx}" y="{ty}" font-size="{ts}" font-weight="500" letter-spacing="-1">Six outfits for your desktop.</text></g></g></svg>'''
    with tempfile.TemporaryDirectory() as t:
        open(t+'/f.conf','w').write(f'<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd"><fontconfig><dir>{SHELL}/assets/fonts</dir><cachedir>{t}</cachedir></fontconfig>'); open(t+'/a.svg','w').write(svg)
        subprocess.run(['rsvg-convert','--unlimited','-o',out,t+'/a.svg'],env={**os.environ,'FONTCONFIG_FILE':t+'/f.conf'},check=True)
make(R+'/assets/banner.png',2560,720,(130,130,1.05),(390,320,190),(150,476,80),(1420,278,1010,370),142,158,(('cat',12,1500,176),('fox',8,2120,176)),56)
make(R+'/assets/social-preview.png',1280,640,(60,40,.75),(250,180,140),(76,288,56),(130,400,1020,210),84,156,(('cat',12,820,110),('fox',8,980,110)),0)
