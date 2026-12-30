"""Six short loops recorded from the real products. args: captures folder, DawaCheck screens folder, Offproof film, name"""
import sys, json, pathlib, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont
S, D, FILM = map(pathlib.Path, sys.argv[1:4]); want = sys.argv[4]; OUT = pathlib.Path(__file__).resolve().parent.parent / 'work'; OUT.mkdir(exist_ok=True); W, H, FPS = 800, 450, 12
L = Image.LANCZOS; ease = lambda t: t * t * (3 - 2 * t)
def rr(size, r):
    m = Image.new('L', (size[0]*3, size[1]*3), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0]*3-1, size[1]*3-1), r*3, fill=255); return m.resize(size, L)
MASK = rr((W, H), 16); EDGE = Image.new('RGBA', (W, H), (0,)*4); ImageDraw.Draw(EDGE).rounded_rectangle((0, 0, W-1, H-1), 16, outline=(140, 150, 165, 95), width=2)
def save(fr, name, q=74, hold=0, fade=5):
    fr = [f.convert('RGB') if f.size == (W, H) else f.convert('RGB').resize((W, H), L) for f in fr]
    fr += [Image.blend(fr[-1], fr[0], ease((i+1)/(fade+1))) for i in range(fade)]; ms = [1000//FPS]*len(fr); ms[len(fr)-fade-1] += hold
    out = []
    for f in fr: g = Image.alpha_composite(f.convert('RGBA'), EDGE); g.putalpha(MASK); out.append(g)
    p = OUT / f'{name}.webp'; out[0].save(p, save_all=True, append_images=out[1:], duration=ms, loop=0, quality=q, method=4, minimize_size=False); print(name, len(fr), 'frames', p.stat().st_size//1024, 'KB')
def rec(name, spans, box):
    f = sorted((S/'rec'/name).glob('*.jpg')); t = json.load(open(S/'rec'/name/'t.json')); r = []
    for a, b, speed in spans:
        for i in range(int((b-a)/speed*FPS)):
            u = (a + i*speed/FPS)*1000; r.append(Image.open(f[min(range(len(t)), key=lambda k: abs(t[k]-u))]).crop(box).resize((W, H), L))
    return r
if want == 'fuelprint': save(rec('fuelprint-old', [(1.9, 4.6, 1), (4.6, 9.2, 1.5)], (110, 118, 1010, 624)), 'fuelprint', 70, 900)
if want == 'goldgraft': save(rec('goldgraft', [(0, 6.4, 1.25)], (0, 0, 1240, 697)), 'goldgraft', 60, 1500)
if want == 'offproof':
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['ffmpeg', '-v', 'error', '-ss', '45.5', '-t', '3.4', '-i', FILM, '-vf', f'fps={FPS},crop=1180:664:370:88,scale={W}:{H}:flags=lanczos', f'{d}/%03d.png'], check=True)
        save([Image.open(p).copy() for p in sorted(pathlib.Path(d).glob('*.png'))], 'offproof', 80, 1500)
if want == 'sentinelward':
    a = Image.open(S/'sw-01-live-ward-12-beds-mid-run.png').convert('RGB'); b = Image.open(S/'sw-02-live-bed-B05-tampering-six-checks.png').convert('RGB'); fr = []
    v = lambda im, x, y, w: im.resize((W, H), L, box=(x, y, x+w, y+w*9/16)); A, B = (0, 0, 1100), (640, 150, 480)
    for i in range(14): fr.append(v(a, *A))
    for i in range(20): e = ease(i/19); fr.append(v(a, *(A[k]+(B[k]-A[k])*e for k in range(3))))
    fr += [fr[-1]]*10; c = v(b, 0, 60, 960); fr += [Image.blend(fr[-1], c, ease((i+1)/6)) for i in range(6)]
    for i in range(20): fr.append(v(b, 0, 60 + 40*ease(i/19), 960))
    save(fr, 'sentinelward', 78, 700)
if want == 'dawacheck':
    bg = Image.new('RGB', (W, H), '#cdb6ee'); ImageDraw.Draw(bg).ellipse((150, -60, 650, 440), fill='#dccaf6')
    def screen(src, box, w): im = Image.open(src).convert('RGB').crop(box); return im.resize((w, round(w*im.height/im.width)), L)
    def body(im, r=30, b=8):
        p = Image.new('RGBA', (im.width+2*b, im.height+2*b), (0,)*4); p.paste(Image.new('RGBA', p.size, '#21102b'), (0, 0), rr(p.size, r+b)); p.paste(im, (b, b), rr(im.size, r)); return p
    def put(on, p, x, y):
        s = Image.new('RGBA', (W, H), (0,)*4); s.paste((60, 20, 90, 105), (x+5, y+16), p.split()[3]); s = s.filter(ImageFilter.GaussianBlur(14)); on.paste(s, (0, 0), s); on.paste(p, (x, y), p)
    put(bg, body(screen(D/'web390_.png', (0, 0, 390, 800), 206)).rotate(5, expand=True, resample=Image.BICUBIC), 80, 80); put(bg, body(screen(D/'web390_box.png', (0, 0, 390, 800), 206)).rotate(-5, expand=True, resample=Image.BICUBIC), 494, 80)
    w = 244; one = screen(D/'app_scan.png', (44, 130, 816, 1690), w); two = screen(D/'web390_result_JDC1778.png', (0, 0, 390, 762), w); h = min(one.height, two.height); fr = []
    def at(e):
        s = Image.new('RGB', (w, h)); s.paste(one, (round(-w*.3*e), 0)); s.paste(two, (round(w*(1-e)), 0)); c = bg.copy(); put(c, body(s, 28), 270, 28); return c
    fr = [at(0)]*16 + [at(1-(1-(i+1)/8)**3) for i in range(8)] + [at(1)]*22; save(fr, 'dawacheck', 80, 900)
if want == 'tote':
    M = '/System/Library/Fonts/Menlo.ttc'; f = ImageFont.truetype(M, 19); F = ImageFont.truetype(M, 27, index=1); fr = []
    T = [('cmd', 'tote get tote1_…'), ('m', 'Opened 4 files (1.2 KB) into box — every file checked.'), ('sp', ''), ('cmd', 'tote quiz --answers answers.txt'), ('B', 'Context received: 4/4 (100%)'), ('ok', '1. Which screen did we stop at?'), ('ok', '2. How do the tests run?'), ('ok', '3. Which day do we deploy?'), ('ok', '4. How is money stored?')]
    def draw(n, k):
        im = Image.new('RGB', (W, H), '#f0e4d0'); g = Image.new('RGBA', (W, H), (0,)*4); ImageDraw.Draw(g).rounded_rectangle((44, 48, 756, 470), 14, fill=(107, 74, 35, 90)); g = g.filter(ImageFilter.GaussianBlur(16)); im.paste(g, (0, 0), g); d = ImageDraw.Draw(im); d.rounded_rectangle((40, 34, 760, 480), 14, fill='#191714'); y = 82
        for i in range(3): d.ellipse((62+i*18, 52, 72+i*18, 62), fill='#4a443b')
        for j, (kind, s) in enumerate(T[:n+1]):
            s = s if j < n else s[:k]; x = 64
            if kind == 'sp': y += 14; continue
            if kind == 'cmd': d.text((x, y), '$', font=f, fill='#e58a4e'); d.text((x+24, y), s, font=f, fill='#f2ede2'); cx = x+24+d.textlength(s, font=f); (j == n) and d.rectangle((cx+2, y+1, cx+12, y+21), fill='#e58a4e'); y += 33
            elif kind == 'm': d.text((x, y), s, font=f, fill='#9a9184'); y += 33
            elif kind == 'B': d.text((x, y+2), s, font=F, fill='#fff'); y += 48
            else: d.line((x+2, y+12, x+7, y+18, x+15, y+5), fill='#8fce84', width=3); d.text((x+26, y), s, font=f, fill='#e9e4da'); y += 31
        return im
    for n, (kind, s) in enumerate(T):
        if kind == 'cmd': fr += [draw(n, k) for k in range(0, len(s)+1, 2)] + [draw(n, 99)]*4
        elif kind != 'sp': fr += [draw(n, 99)]*(6 if kind == 'B' else 4)
    save(fr, 'tote', 84, 1600)
