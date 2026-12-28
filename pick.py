"""Picks today's picture for every series and saves it as OUT/<series>.jpg for link previews.
Each series is shuffled and gone through once before any picture comes back. Pictures are never cropped or enlarged.
Usage: node list.mjs BASE > list.json; python3 pick.py BASE list.json OUT [YYYY-MM-DD]
leave-out.txt holds pictures that must never be picked, one per line: series, space, id."""
import datetime, io, json, os, random, sys, time, urllib.request
from PIL import Image
base, series, out = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3]
day = (datetime.date.fromisoformat(sys.argv[4]) if len(sys.argv) > 4 else datetime.date.today()).toordinal()
here = os.path.dirname(os.path.abspath(__file__))
skip = {tuple(l.split(None, 1)) for l in open(os.path.join(here, 'leave-out.txt')).read().splitlines() if l.strip() and l[0] != '#'}

def get(path):
    for n in range(4):
        try:
            with urllib.request.urlopen(base + path, timeout=60) as r: return Image.open(io.BytesIO(r.read())).convert('RGB')
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            if n == 3: raise
        except OSError:
            if n == 3: raise
        time.sleep(2 ** n)

def frame(im):      # Apple asks for a width of 900 or more
    w, h = im.size
    if w >= h and w / h < 2.2 and w >= 900: return im.resize((1200, round(h * 1200 / w)), Image.LANCZOS) if w > 1200 else im
    if h <= w <= 820: W, H = 900, 600
    else:
        k = min(1, 1120 / max(w, h)); im = im.resize((round(w * k), round(h * k)), Image.LANCZOS); W, H = 1200, 1200 if im.height > 560 else 630
    c = Image.new('RGB', (W, H), 'white'); c.paste(im, ((W - im.width) // 2, (H - im.height) // 2)); return c

os.makedirs(out, exist_ok=True)
for slug, all_ in series.items():
    items = [i for i in all_ if (slug, i['id']) not in skip]; n = len(items)
    order = list(range(n)); random.Random(f'{slug} {day // n}').shuffle(order); it = items[order[day % n]]
    im = None
    if it['file'].startswith('img/'): im = get(it['file'].replace('img/', 'img/big/', 1))      # the larger copy, where there is one
    im = im or get(it['file'])
    if im is None: raise SystemExit(f'{slug}: {it["file"]} not found')
    if 'box' in it: x, y, w, h = it['box']; im = im.crop((x, y, x + w, y + h))
    f = frame(im); f.save(f'{out}/{slug}.jpg', quality=88); print(slug, it['id'], f.size, f'{n} to pick from')
