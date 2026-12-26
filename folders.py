#!/usr/bin/env python3
"""Folders in another colour. usage: ./folders.py COLOUR [PACK...]
COLOUR: violet (as they come), blue, sea, green, olive, yellow, orange, red, pink, brown, grey, or your own like '#2f6be6'
PACK:   colour, light, dark; without one, every installed pack of these three. The others have no colour.
Only the packs that install.sh put in your home folder change. Nothing else is needed, and 'violet' undoes it."""
import colorsys, os, re, struct, sys, zlib
VIOLET='#7341b9'      # the colour they are painted in
COLOURS={'violet':VIOLET,'blue':'#2f6be6','sea':'#3a8f96','green':'#3f9d4c','olive':'#9cb44a','yellow':'#e8b21f','orange':'#e8701f','red':'#d63a44','pink':'#dc4f94','brown':'#8d6242','grey':'#7d7d86'}
PACKS={'colour':'Avela-Colour','light':'Avela-Light','dark':'Avela-Dark'}
OWN=re.compile(r'folder-(black|grey|white|blue|cyan|green|yellow|orange|red|magenta|violet|brown)\.png$')      # someone chose that very colour for a folder
def hls(x): return colorsys.rgb_to_hls(*(int(x[i:i+2],16)/255 for i in (1,3,5)))
def turned(png,colour,pack):
    """the same picture in another colour: only its table of colours changes"""
    (h0,l0,s0),(h,l,s)=hls(VIOLET),hls(colour); light=max(.8,min(1.5,1+(l-l0)*1.1)) if pack=='colour' else 1; strong=min(1.35,s/s0)
    out,at=png[:8],8
    while at<len(png):
        n,=struct.unpack('>I',png[at:at+4]); kind,data=png[at+4:at+8],png[at+8:at+8+n]; at+=12+n
        if kind==b'PLTE':
            new=[]
            for i in range(0,n,3):
                a,b,c=colorsys.rgb_to_hls(*(v/255 for v in data[i:i+3])); new+=colorsys.hls_to_rgb((a+h-h0)%1,min(1,b*light),min(1,c*strong))
            data=bytes(round(v*255) for v in new)
        out+=struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data))
    return out
def paint(source,target,colour,pack):
    """every folder of a theme, from the pictures as they came"""
    n=0
    for size in sorted(os.listdir(source)):
        d=f'{source}/{size}/places'
        for f in sorted(os.listdir(d)) if os.path.isdir(d) else ():
            p=f'{target}/{size}/places/{f}'
            if not f.endswith('.png') or OWN.match(f) or os.path.islink(f'{d}/{f}') or os.path.islink(p) or not os.path.isfile(p): continue
            with open(f'{d}/{f}','rb') as h: new=turned(h.read(),colour,pack)
            with open(p+'.new','wb') as h: h.write(new)
            os.replace(p+'.new',p); n+=1
    return n
def main():
    if len(sys.argv)<2 or sys.argv[1] in ('-h','--help'): sys.exit(__doc__)
    colour=COLOURS.get(sys.argv[1],sys.argv[1].lower()); packs=sys.argv[2:] or list(PACKS)
    if not re.fullmatch('#[0-9a-f]{6}',colour): sys.exit(f'{sys.argv[1]} is not a colour I know. A colour of your own looks like \'#2f6be6\'.')
    if set(packs)-set(PACKS): sys.exit('These packs have coloured folders: '+', '.join(PACKS))
    here=os.path.dirname(os.path.abspath(__file__)); to=(os.environ.get('XDG_DATA_HOME') or os.path.expanduser('~/.local/share'))+'/icons'; done=0
    for p in packs:
        t=f'{to}/{PACKS[p]}'
        if not os.path.isfile(t+'/.avela-icons') or os.path.islink(t): continue
        done+=1; print(f'{PACKS[p]}: {paint(f"{here}/themes/{PACKS[p]}",t,colour,p)} pictures'); os.utime(t)
    if not done: sys.exit('None of these packs is installed. Run ./install.sh first.')
    print('Log out and in if you still see the old colour.')
if __name__=='__main__': main()
