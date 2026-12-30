"""make_list.py [folder] [--take <mod> <file.zmmap>]: checks every mod in mods/ and writes mods.txt, the list the game reads.
A mod without "sha256" in its mod.json ( or with another "file" than it was checked with ) is fetched and looked through first.
--take: the file is on this computer already, nothing is fetched."""
import hashlib,io,json,re,sys,tempfile,time,urllib.request,zipfile
from pathlib import Path
KINDS={'.txt','.ff','.kbz','.iwd','.map','.png','.jpg'}; INSIDE={'.iwi','.wav','.mp3','.dds','.pcm','.txt','.bik','.csv','.gsc','.csc','.vision'}
FILE=re.compile(r'https://github\.com/[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}/releases/download/[A-Za-z0-9._+-]{1,100}/[A-Za-z0-9._-]{1,100}\.zmmap'); FOLDER=re.compile(r'[A-Za-z0-9_-]{1,40}')
DEVICE=re.compile(r'(con|prn|aux|nul|clock\$|com\d|lpt\d)',re.I)
def good(p):
    parts=p.split('/')
    return 0<len(p)<=120 and len(parts)<=6 and all(re.fullmatch(r'[A-Za-z0-9_\-. ()+]+',x) and x[0] not in '. ' and x[-1] not in '. ' and not DEVICE.fullmatch(x.split('.')[0]) for x in parts) and Path(p).suffix.lower() in KINDS
def total(b,v=14695981039346656037):
    for c in b: v=(v^c)*1099511628211&0xffffffffffffffff
    return v
def look(path):
    """what is in a .zmmap; raises ValueError with what is wrong. The sums of the files inside are the game's business: ours is over all of it."""
    size=path.stat().st_size
    with path.open('rb') as f:
        begin=f.read(20); n=int.from_bytes(begin[8:12],'little')
        if begin[:8]!=b'ZMMAP001' or n>2<<20 or n>size-20: raise ValueError('this is no map file of the game')
        head=f.read(n); at=0
        if total(head)!=int.from_bytes(begin[12:20],'little'): raise ValueError('it is damaged')
        def num(k):
            nonlocal at
            if at+k>len(head): raise ValueError('it is damaged')
            at+=k; return int.from_bytes(head[at-k:at],'little')
        def text():
            nonlocal at
            k=num(1); at+=k
            if at>len(head): raise ValueError('it is damaged')
            return head[at-k:at].decode('latin1')
        folder,name,maker,version=text(),text(),text(),text(); count=num(4); files=[]; seen=set()
        if not FOLDER.fullmatch(folder) or not 0<count<=5000: raise ValueError('it is damaged')
        for _ in range(count):
            p,b,_s=text(),num(8),num(8)
            if not good(p) or p.lower() in seen: raise ValueError(f'a file in it is not allowed: {p}')
            seen.add(p.lower()); files.append((p,b))
        if at!=len(head) or 20+n+sum(b for _,b in files)!=size: raise ValueError('it is damaged')
        notes=None
        for p,b in files:
            start=f.tell()
            if p=='mod.txt': notes=f.read(min(b,65536)).decode('latin1')
            if p.lower().endswith('.iwd'):
                try: names=zipfile.ZipFile(io.BytesIO(f.read(b))).namelist()
                except zipfile.BadZipFile: raise ValueError(f'damaged archive: {p}')
                for x in names:
                    if not x.endswith('/') and Path(x).suffix.lower() not in INSIDE: raise ValueError(f'a file in {p} is not allowed: {x}')
            f.seek(start+b)
    if notes is None: raise ValueError('mod.txt is missing')
    keys={}
    for l in notes.splitlines():
        if '=' in l and not l.startswith('#'): k,v=l.split('=',1); keys.setdefault(k.strip().lower(),v.strip())
    if 'workshop' in keys: raise ValueError('it was converted from the Steam Workshop, that is not shared here')
    return folder,keys.get('name') or name,keys.get('version') or version or '1',[p for p,_ in files],bool(keys.get('map'))
def plain(s,most): return re.sub(r'\s+',' ',''.join(c for c in str(s) if c.isprintable() or c in '\n\t')).strip()[:most]
def main():
    a=sys.argv[1:]; take=None
    if '--take' in a: i=a.index('--take'); take=(a[i+1],Path(a[i+2])); del a[i:i+3]
    R=Path(a[0]) if a else Path(__file__).parent; bad=[]; lines=[]
    for d in sorted(p for p in (R/'mods').iterdir() if p.is_dir()):
        say=lambda s:bad.append(f'{d.name}: {s}'); note=d/'mod.json'
        try: t=json.loads(note.read_text('utf8'))
        except (OSError,ValueError) as e: say(f'mod.json: {e}'); continue
        before=len(bad)
        for k in ('name','maker','licence','about','file'):
            if not str(t.get(k,'')).strip(): say(f'mod.json has no "{k}"')
        if not FOLDER.fullmatch(d.name): say('the folder name may only have letters, digits, _ and -')
        if not FILE.fullmatch(str(t.get('file',''))): say('"file" has to be a .zmmap file in a release on GitHub')
        pics=[p for p in (d/'picture.jpg',d/'picture.png') if p.is_file()]
        if pics and (pics[0].stat().st_size>1<<20 or pics[0].read_bytes()[:3] not in (b'\xff\xd8\xff',b'\x89PN')): say('the picture is no .jpg or .png, or larger than 1 MB')
        for f in d.rglob('*'):
            if f.is_file() and f!=note and f not in pics: say(f'{f.name} does not belong here')
        if len(bad)>before: continue
        if not t.get('sha256') or t.get('checked')!=t['file'] or (take and take[0]==d.name):
            with tempfile.TemporaryDirectory() as tmp:
                p=take[1] if take and take[0]==d.name else Path(tmp)/'mod.zmmap'
                if not take or take[0]!=d.name:
                    print('fetching',t['file'])
                    try:
                        with urllib.request.urlopen(urllib.request.Request(t['file'],headers={'User-Agent':'ZM2-Mods'}),timeout=60) as r, p.open('wb') as o:
                            while b:=r.read(1<<20): o.write(b)
                    except OSError as e: say(f'could not be fetched: {e}'); continue
                try: folder,name,version,files,ismap=look(p)
                except ValueError as e: say(str(e)); continue
                if folder!=d.name: say(f'the folder has to be called {folder}, like the one in the file'); continue
                h=hashlib.sha256()
                with p.open('rb') as f:
                    while b:=f.read(1<<20): h.update(b)
                t.update(version=plain(version,12),map=ismap,bytes=p.stat().st_size,sha256=h.hexdigest(),checked=t['file'],date=int(time.time()))
                print(d.name,'is all right:',*files,sep='\n  ')
            note.write_text(json.dumps(t,indent=1,ensure_ascii=False)+'\n','utf8',newline='\n')
        lines.append('\t'.join([d.name,plain(t['name'],40),plain(t['maker'],32),plain(t['version'],12),'map' if t['map'] else 'mod',str(t['bytes']),t['sha256'],str(t['date']),t['file'],f'mods/{d.name}/{pics[0].name}' if pics else '',plain(t['about'],400)]))
    if bad: print(*bad,sep='\n'); return 1
    (R/'mods.txt').write_text('zm2 mods 1\n'+''.join(l+'\n' for l in lines),'utf8',newline='\n'); print(len(lines),'mods'); return 0
if __name__=='__main__': sys.exit(main())
