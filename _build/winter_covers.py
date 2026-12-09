# Winter covers for Facebook / Instagram (4 scenes x 3 formats), in the Enjoy Moldova style.
# Usage: python -I _build/winter_covers.py  ->  ../de-aprobat/iarna/m<N>-<format>.png
import os, re, base64, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OUT = os.path.join(os.path.dirname(ROOT), 'de-aprobat', 'iarna')
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
logo = open(os.path.join(ROOT, 'img', 'logo.svg'), encoding='utf8').read().replace('#5f4e4a', '#ffffff')
logo = 'data:image/svg+xml;base64,' + base64.b64encode(logo.encode()).decode()
orn = re.search(r'--orn:(url\("data:image/svg\+xml,[^)]*"\))', open(os.path.join(ROOT, 'style.css'), encoding='utf8').read()).group(1)
b64 = lambda p: 'data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode()

SCENES = {  # title, line, focal point of the photo (background-position)
    1: ('Winter in Moldova', 'Snowy vineyards, warm wineries, quiet roads', '60% 40%'),
    2: ('Winter in Moldova', 'Candlelit wine cellars and tastings all winter', '45% 50%'),
    3: ('Winter in Moldova', 'Snowy villages, monasteries and old traditions', '70% 45%'),
    4: ('Winter in Moldova', 'Mulled wine, plăcinte and festive tables', '50% 60%'),
}
FORMATS = {'fb-cover': (1640, 624), 'ig-post': (1080, 1350), 'ig-story': (1080, 1920)}

def page(n, fmt, w, h):
    title, line, pos = SCENES[n]
    wide = w > h
    # Facebook crops the cover on phones and puts the profile photo bottom-left: text sits centred-right, inside the safe middle
    box = ('right:120px;top:50%;transform:translateY(-50%);width:640px;text-align:left' if wide else
           'left:80px;right:80px;bottom:%dpx;text-align:left' % (230 if fmt == 'ig-story' else 120))
    size = 92 if wide else 112
    shade = ('linear-gradient(90deg,rgba(18,8,12,0) 35%,rgba(18,8,12,.72) 100%)' if wide else
             'linear-gradient(180deg,rgba(18,8,12,.35) 0%,rgba(18,8,12,0) 25%,rgba(18,8,12,0) 45%,rgba(18,8,12,.85) 100%)')
    return f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@500;600;700&display=swap" rel="stylesheet">
<style>*{{margin:0;box-sizing:border-box}}html,body{{width:{w}px;height:{h}px;overflow:hidden}}
body{{position:relative;background:#1d1513 url({b64(os.path.join(OUT, f'bg{n}.jpg'))}) {pos}/cover no-repeat;font-family:Inter,Arial,sans-serif;color:#fff}}
.shade{{position:absolute;inset:0;background:{shade}}}
.orn{{position:absolute;left:0;right:0;{'bottom:0' if wide else 'top:0'};height:22px;background:{orn} repeat-x center/auto 18px;background-color:rgba(250,246,240,.92)}}
.logo{{position:absolute;{'right:120px;top:70px' if wide else 'left:80px;top:90px'};height:{70 if wide else 92}px}}
.box{{position:absolute;{box}}}
.k{{display:inline-block;font-weight:700;font-size:{20 if wide else 26}px;letter-spacing:.16em;text-transform:uppercase;color:#ffd1bf;margin-bottom:14px}}
h1{{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:{size}px;line-height:1.02;letter-spacing:-.01em;text-shadow:0 2px 24px rgba(0,0,0,.45)}}
p{{font-size:{30 if wide else 40}px;line-height:1.3;margin-top:18px;font-weight:500;text-shadow:0 1px 14px rgba(0,0,0,.5)}}
.url{{display:inline-block;margin-top:{26 if wide else 40}px;padding:{'12px 26px' if wide else '18px 34px'};border-radius:999px;background:#8e0442;font-weight:700;font-size:{24 if wide else 32}px}}
</style></head><body><div class="shade"></div><div class="orn"></div><img class="logo" src="{logo}" alt="">
<div class="box"><h1>{title}</h1><p>{line}</p><span class="url">moldova.solei.md</span></div></body></html>'''

for n in SCENES:
    for fmt, (w, h) in FORMATS.items():
        hp = os.path.join(OUT, f'_m{n}-{fmt}.html'); open(hp, 'w', encoding='utf8').write(page(n, fmt, w, h))
        png = os.path.join(OUT, f'm{n}-{fmt}.png')
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=3000', f'--window-size={w},{h}',
                        f'--screenshot={png}', 'file:///' + hp.replace(os.sep, '/')], capture_output=True)
        os.remove(hp); print(png)
