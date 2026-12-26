#!/usr/bin/env python3
"""Looks the themes over: check.py [folder of themes]. Silent about what is right, says what is wrong. Needs nothing but Python."""
import configparser, os, re, struct, sys, zlib
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else ROOT+'/themes'
ALL=('Avela-Colour','Avela-Light','Avela-Dark','Avela-Glass','Avela-Paper','Avela-Line'); bad=[]
PRIVATE=re.compile(rb'/home/\w|/run/user|[\w.]+@[\w-]+\.\w{2,}|file://')
def png(p,n):
    b=open(p,'rb').read()
    if b[:8]!=b'\x89PNG\r\n\x1a\n': return 'not a PNG'
    at,seen,data=8,{},b''
    while at<len(b):
        k,=struct.unpack('>I',b[at:at+4]); kind=b[at+4:at+8]; c=b[at+8:at+8+k]
        if zlib.crc32(kind+c)!=struct.unpack('>I',b[at+8+k:at+12+k])[0]: return 'broken'
        seen[kind]=c; at+=12+k
        if kind==b'IDAT': data+=c
    if set(seen)-{b'IHDR',b'PLTE',b'tRNS',b'IDAT',b'IEND'}: return 'metadata: '+b' '.join(seen).decode()
    w,h,bits,how=struct.unpack('>IIBB',seen[b'IHDR'][:10])
    if (w,h)!=(n,n): return f'is {w} x {h}'
    if len(set(zlib.decompress(data)))<4: return 'empty'
for t in ALL:
    T=f'{D}/{t}'
    if not os.path.isfile(T+'/index.theme'): bad.append(t+': no index.theme'); continue
    c=configparser.ConfigParser(interpolation=None); c.optionxform=str; c.read(T+'/index.theme'); h=c['Icon Theme']; dirs=h['Directories'].split(',')
    for k in ('Name','Comment','Inherits','Directories'):
        if not h.get(k): bad.append(f'{t}: no {k}')
    if set(dirs)!=set(c.sections())-{'Icon Theme'}: bad.append(t+': Directories and the sections differ')
    if len(dirs)!=len(set(dirs)): bad.append(t+': a folder is listed twice')
    real={os.path.relpath(r,T) for r,_,fs in os.walk(T) if fs and r!=T}
    if real!=set(dirs): bad.append(f'{t}: listed or there, not both: {sorted(real^set(dirs))}')
    if not os.path.isfile(T+'/.avela-icons'): bad.append(t+': no marker')
    where={}; files=links=0
    for d in dirs:
        s=c[d]; n=int(s['Size'])
        if s['Type'] not in ('Fixed','Scalable') or not s.get('Context'): bad.append(f'{t}/{d}: Type or Context')
        if d[0]!='s' and d.split('/')[0]!=f'{n}x{n}': bad.append(f'{t}/{d}: Size={n}')
        for f in sorted(os.listdir(f'{T}/{d}')) if os.path.isdir(f'{T}/{d}') else ():
            p=f'{T}/{d}/{f}'; q=f'{t}/{d}/{f}'; name=f.rsplit('.',1)[0]
            if where.setdefault(name,d.split('/')[1])!=d.split('/')[1]: bad.append(q+': the name is in another kind as well')
            if os.path.islink(p):
                links+=1; to=os.readlink(p)
                if '/' in to or not os.path.isfile(p): bad.append(f'{q}: leads to {to}')
                elif os.path.islink(f'{T}/{d}/{to}'): bad.append(q+': a link to a link')
                continue
            files+=1; why=None
            if f.endswith('.png'): why=png(p,n)
            elif f.endswith('.svg'):
                b=open(p,'rb').read(); why='not an SVG' if not b.startswith(b'<svg') or not b.rstrip().endswith(b'</svg>') else 'empty' if not re.search(rb'<(path|circle|rect|g|line|polygon|ellipse)\b',b) else 'metadata' if re.search(rb'<metadata|inkscape|sodipodi|<!--|<image',b) else None
            else: why='what is this?'
            if why: bad.append(f'{q}: {why}')
    print(f'{t}: {len(where)} names, {files} pictures, {links} links, {len(dirs)} folders')
if D==ROOT+'/themes':      # and the rest of the repository
    for r,ds,fs in os.walk(ROOT):
        ds[:]=[d for d in ds if d not in ('.git','themes','__pycache__')]
        for f in fs:
            p=os.path.join(r,f); b=open(p,'rb').read()
            if f!='check.py' and PRIVATE.search(b) and not f.endswith(('.png','.webp')): bad.append(os.path.relpath(p,ROOT)+': something private?')
            if f.endswith('.png') and re.search(rb'(tEXt|iTXt|zTXt|eXIf|tIME)',b): bad.append(os.path.relpath(p,ROOT)+': metadata')
            if f.endswith('.webp') and re.search(rb'(EXIF|XMP )',b): bad.append(os.path.relpath(p,ROOT)+': metadata')
if bad: print('\n'.join(bad[:60])+f'\n{len(bad)} things to look at')
sys.exit(bool(bad))
