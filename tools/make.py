#!/usr/bin/env python3
"""Puts the six themes together. usage: make.py <built folder> <shell's color folder> <out>     update-from-shell.sh runs it
<built folder> is what the shell's icons/build.py leaves in ~/.local/share. Needs Pillow with libimagequant."""
import base64, colorsys, io, os, re, shutil, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(HERE)); sys.dont_write_bytecode=True
import folders
PACKS={'normal':('Avela-Colour','Avela','Icons in full colour'),'light':('Avela-Light','Avela Light','Icons in colour on white tiles'),'dark':('Avela-Dark','Avela Dark','Icons in colour on black tiles'),
    'clear':('Avela-Glass','Avela Glass','Icons of clear glass, for a dark background'),'paper':('Avela-Paper','Avela Paper','Icons cut out of white card'),'line':('Avela-Line','Avela Fine line','Icons as a fine outline, for a dark background')}
DRAWN=('clear','paper','line')      # these have a drawing of their own for every size
SIZES=(16,22,24,32,48); FINE=(16,18,20,22,24,26,28,30,32,40,48); BIG=192
KINDS={'places':('places','Places'),'mimes':('mimetypes','MimeTypes'),'devices':('devices','Devices'),'apps':('apps','Applications'),'preferences':('categories','Categories'),'emblems':('emblems','Emblems'),'weather':('status','Status'),'status':('status','Status'),'actions':('actions','Actions')}
SAME={'folder-remote-open':'folder-remote','knetattach':'folder-remote','org.kde.plasma.folder':'folder','printer-error':'printer','printer-warning':'printer','printer-network':'printer','printer-laser':'printer','cups':'printer','cupsprinter':'printer',
    'drive-harddisk-system':'drive-harddisk-root','input-mouse-battery':'input-mouse','network-card':'network-wired','audio-headset-bluetooth':'audio-headset','audio-headphones-bluetooth':'audio-headphones','audio-speakers-bluetooth':'audio-speakers'}      # the packs have a better drawing for these
SKIP=re.compile(r'avela(?!-settings$)|start-here')      # signs of the shell itself; the start button keeps the one of your system
GREY='#8a8791'      # thin signs, where nothing colours them: to be seen on light and on dark
COLOUR={'blue':'#2f6be6','cyan':'#17a9c4','green':'#3f9d4c','yellow':'#e8b21f','orange':'#e8701f','red':'#d63a44','magenta':'#dc4f94','brown':'#8d6242'}
def picture(svg,n):
    """the picture inside; the pack of fine lines is drawn in vectors, and those are sharp when they are drawn as large as they are needed"""
    with open(svg) as f: m=re.search('base64,([^"]+)"',f.read())
    return Image.open(io.BytesIO(base64.b64decode(m[1]) if m else subprocess.run(['rsvg-convert','-w',str(n),'-h',str(n),svg],capture_output=True,check=True).stdout)).convert('RGBA')
def vector(svg):
    with open(svg) as f: return "base64," not in f.read()
def small(im,n):
    if im.width==n: return im
    im=im.convert('RGBa'); return (im.reduce(2) if im.width==2*n else im.resize((n,n),Image.LANCZOS)).convert('RGBA')
def write(im,p):
    im.quantize(256,method=Image.Quantize.LIBIMAGEQUANT).save(p,'PNG',optimize=True)
def job(a):
    src,todo=a
    im=picture(src,todo[0][1])
    for p,n in todo:
        if im.width<n or im.width!=n and vector(src): im=picture(src,n)
        write(small(im,n),p)
    return len(todo)
def grey(svg): return re.sub('#([0-9a-f]{6})',lambda m:'#'+f"{round(sum(w*int(m[1][i:i+2],16) for w,i in ((.3,0),(.59,2),(.11,4)))):02x}"*3,svg)
def theme(pack,built,engine,out):
    """writes links and vectors, gives back the pictures that are still to be made"""
    folder,name,what=PACKS[pack]; T=f'{out}/{folder}'; icons=built+'/avela/icons'; shell=built+'/icons/Avela'; seen=set(); jobs={}; dirs={}
    fine=FINE if pack in DRAWN else SIZES
    def place(d,kind): 
        k,c=KINDS[kind]; os.makedirs(f'{T}/{d}/{k}',exist_ok=True); dirs.setdefault(f'{d}/{k}',c); return f'{T}/{d}/{k}'
    def scan(d,ok=lambda k:True):
        """the names of a folder: drawings first, then the other names they go by"""
        r={f[:-4]:os.path.basename(os.path.realpath(f'{d}/{f}'))[:-4] for f in sorted(os.listdir(d)) if f.endswith('.svg')}
        return {k:v for k,v in r.items() if k not in seen and not SKIP.match(k) and ok(k)}
    def lay(names,kind,sizes,ext,make):
        """each drawing once in every size, its other names as links"""
        by={}
        for k,v in names.items(): by.setdefault(v,[]).append(k)
        for v,ks in by.items():
            first=v if v in ks else ks[0]
            for n,d in sizes:
                p=place(d,kind); make(v,n,f'{p}/{first}.{ext}')
                for k in ks:
                    if k!=first: os.symlink(f'{first}.{ext}',f'{p}/{k}.{ext}')
        seen.update(names)
    size=lambda n:(n,f'{n}x{n}'); line=set(os.listdir(shell+'/actions/22'))|set(os.listdir(shell+'/status/22')); thin=lambda k:k+'.svg' not in line
    # programs and settings
    b=f'{icons}/brands/{pack}'; settings={f[:-4] for f in os.listdir(f'{icons}/styles/{pack}/masters/preferences/scalable')}
    def brand(v,n,p): jobs.setdefault(f'{b}/{n if pack in DRAWN and n!=BIG else "scalable"}/{v}.svg',[]).append((p,n))
    other={f[:-4] for kind in ('places','mimes','devices') for f in os.listdir(f'{icons}/styles/{pack}/masters/{kind}/scalable')}      # the fine lines have those among the programs as well
    names=scan(b+'/scalable',lambda k:k not in other)
    for kind,part in (('apps',{k:v for k,v in names.items() if v not in settings}),('preferences',{k:v for k,v in names.items() if v in settings})): lay(part,kind,[size(n) for n in (*fine,BIG)],'png',brand)
    # folders, files, devices
    for kind in ('places','mimes','devices','apps'):
        d=f'{icons}/styles/{pack}/masters/{kind}/scalable'; names=scan(d,thin)
        names.update({k:names[v] for k,v in SAME.items() if v in names and k not in seen})
        lay(names,kind,[size(n) for n in (*SIZES,BIG)],'png',lambda v,n,p: jobs.setdefault(f'{d}/{v}.svg',[]).append((p,n)))
    # what the packs do not have, and the thin signs
    sub=engine['swap'](engine['mapper'](folders.VIOLET)[0])
    for kind in ('places','mimes','devices','apps','preferences','emblems','weather'):
        d=f'{shell}/{kind}/scalable'
        def flat(v,n,p):
            t=sub(open(f'{d}/{v}.svg').read()); t=grey(t) if pack in DRAWN and kind!='emblems' and not v.startswith('dialog') else t; open(p,'w').write(t)
        lay(scan(d),kind,[(0,'scalable')],'svg',flat)
    for kind in ('status','actions'):
        def sign(v,n,p): open(p,'w').write(open(f'{shell}/{kind}/{n}/{v}.svg').read().replace('#f0eae2',GREY))
        lay(scan(f'{shell}/{kind}/22'),kind,[size(16),size(22)],'svg',sign)
    # the pictures of a size fit that size exactly; everything between and above is made from the big one
    order=sorted(dirs,key=lambda d:(int(d.split('x')[0]) if d[0]!='s' else 999,d))
    low=19 if pack in DRAWN else 17      # Qt goes through the folders by name and would take 192 before 16 and 18
    o=f'[Icon Theme]\nName={name}\nComment={what}\nInherits=breeze,Adwaita,hicolor\nExample=folder\nFollowsColorScheme=true\nDirectories={",".join(order)}\n'
    for d in order:
        n=48 if d[0]=='s' else int(d.split('x')[0]); wide=n==BIG or d[0]=='s' or d in ('22x22/actions','22x22/status')
        o+=f'\n[{d}]\nContext={dirs[d]}\nSize={n}\n'+(f'MinSize={low if n==BIG else 8}\nMaxSize=512\nType=Scalable\n' if wide else 'Type=Fixed\n')
    open(T+'/index.theme','w').write(o); open(T+'/.avela-icons','w').write('avela-icons\nhttps://github.com/kalachbeg/avela-icons\nGPL-3.0-or-later\n')
    return list(jobs.items())
if __name__=='__main__':
    if len(sys.argv)!=4: sys.exit(__doc__)
    built,color,out=map(os.path.abspath,sys.argv[1:]); sys.path.insert(0,color); engine={'__name__':'engine','__file__':color+'/avela-color'}; todo=[]
    code,start,_=open(color+'/avela-color').read().rpartition('\nmain()'); assert start; exec(code,engine)      # its drawing parts, without starting it
    for p in PACKS:
        shutil.rmtree(f'{out}/{PACKS[p][0]}',ignore_errors=True); todo+=theme(p,built,engine,out)
    with ProcessPoolExecutor(4) as e: print(sum(e.map(job,todo,chunksize=16)),'pictures')
    for p,(t,*_) in PACKS.items():       # folder-red and the like, from the plain folder
        if p in DRAWN: continue
        for n in (*SIZES,BIG):
            d=f'{out}/{t}/{n}x{n}/places'
            for c,x in COLOUR.items(): open(f'{d}/folder-{c}.png','wb').write(folders.turned(open(d+'/folder.png','rb').read(),x,'colour' if p=='normal' else p))
