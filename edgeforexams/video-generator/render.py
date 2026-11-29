#!/usr/bin/env python3
"""Render vertical (1080x1920) short videos from a JSON list of video specs.

Usage: python3 render.py videos.json out_dir [video_id ...]

Each video = list of scenes; each scene = duration + items that appear at time t.
Item types: text, panel, pill, bar, stack, bracket, leaf.
"""
import json, os, subprocess, sys, math
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FONT_DIR = '/usr/share/fonts/opentype/inter/'
WEIGHTS = {'regular': 'Inter-Regular.otf', 'medium': 'Inter-Medium.otf', 'semibold': 'Inter-SemiBold.otf',
           'bold': 'Inter-Bold.otf', 'black': 'Inter-Black.otf'}
PALETTE = {'bg': '#0B1F3A', 'panel': '#12305A', 'ink': '#FFFFFF', 'quiet': '#9FB3CF', 'line': '#3A5A86',
           'green': '#34D399', 'yellow': '#FACC15', 'blue': '#60A5FA', 'orange': '#FB923C', 'pink': '#F472B6',
           'navy': '#0B1F3A', 'grey': '#4B6283'}
RAMP = 0.35  # seconds for an item to fade/slide in
_fonts = {}


def font(size, weight='regular'):
    key = (size, weight)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(FONT_DIR + WEIGHTS[weight], size)
    return _fonts[key]


def rgba(c, a=1.0):
    c = PALETTE.get(c, c).lstrip('#')
    return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), int(255 * a))


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def wrap(text, f, maxw):
    lines = []
    for para in text.split('\n'):
        words, cur = para.split(' '), ''
        for w_ in words:
            trial = (cur + ' ' + w_).strip()
            if f.getlength(trial) <= maxw or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = w_
        lines.append(cur)
    return lines


_IMG = {}

def draw_item(img, it, p, accent):
    """Draw item `it` onto RGBA image `img` at progress p (0..1)."""
    a = ease(p)
    dy = int((1 - a) * 28)
    d = ImageDraw.Draw(img)
    col = lambda c, k=1.0: rgba(accent if c == 'accent' else c, a * k)
    kind = it['type']
    if kind == 'text':
        f = font(it.get('size', 56), it.get('weight', 'regular'))
        maxw = it.get('maxw', 900)
        lines = wrap(it['text'], f, maxw)
        lh = int(it.get('size', 56) * it.get('lh', 1.2))
        y = it['y'] + dy
        for ln in lines:
            w_ = f.getlength(ln)
            align = it.get('align', 'center')
            x = it.get('x', 90) if align == 'left' else (W - w_) / 2 if align == 'center' else it.get('x', 990) - w_
            d.text((x, y), ln, font=f, fill=col(it.get('color', 'ink')))
            y += lh
    elif kind == 'panel':
        d.rounded_rectangle([it['x'], it['y'] + dy, it['x'] + it['w'], it['y'] + it['h'] + dy],
                            radius=it.get('r', 32), fill=col(it.get('color', 'panel')))
    elif kind == 'pill':
        f = font(it.get('size', 52), it.get('weight', 'bold'))
        tw = f.getlength(it['text'])
        pw, ph = tw + 2 * it.get('padx', 44), it.get('size', 52) + 2 * it.get('pady', 26)
        x0, y0 = (W - pw) / 2, it['y'] + dy
        d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], radius=ph / 2, fill=col(it.get('color', 'accent')))
        d.text((x0 + it.get('padx', 44), y0 + it.get('pady', 26) - it.get('size', 52) * 0.08), it['text'],
               font=f, fill=col(it.get('text_color', 'navy')))
    elif kind == 'bar':  # row of equal units, grows from left
        n, u, h = it['units'], it['u'], it.get('h', 90)
        x0, y0 = it['x'], it['y']
        c = it.get('color', 'blue')
        grow = a * n * u
        if 'label' in it:
            d.text((it.get('label_x', 90), y0 + h / 2 - 26), it['label'], font=font(48, 'semibold'), fill=col('ink'))
        if grow > 1:
            d.rectangle([x0, y0, x0 + grow, y0 + h], fill=col(c, 0.28))
        for i in range(n + 1):
            xx = x0 + i * u
            if xx <= x0 + grow + 0.5:
                d.line([xx, y0, xx, y0 + h], fill=col(c), width=5)
        if grow > 1:
            d.line([x0, y0, x0 + grow, y0], fill=col(c), width=5)
            d.line([x0, y0 + h, x0 + grow, y0 + h], fill=col(c), width=5)
        for lab in it.get('inside', []):  # text inside units: {at: unit index (float), text}
            if a > 0.6:
                f = font(40, 'semibold')
                tx = x0 + lab['at'] * u - f.getlength(lab['text']) / 2
                d.text((tx, y0 + h / 2 - 24), lab['text'], font=f, fill=col('ink'))
    elif kind == 'stack':  # segments [{w, color, text, sub}]
        x, y0, h = it['x'], it['y'], it.get('h', 110)
        for seg in it['segments']:
            ww = seg['w'] * a
            d.rectangle([x, y0, x + ww, y0 + h], fill=col(seg['color'], 0.35), outline=col(seg['color']), width=5)
            if a > 0.7:
                f = font(seg.get('size', 40), 'bold')
                d.text((x + seg['w'] / 2 - f.getlength(seg['text']) / 2, y0 + h / 2 - 26), seg['text'], font=f, fill=col('ink'))
                if seg.get('sub'):
                    fs = font(34, 'medium')
                    d.text((x + seg['w'] / 2 - fs.getlength(seg['sub']) / 2, y0 + h + 22), seg['sub'], font=fs, fill=col('quiet'))
            x += seg['w']
    elif kind == 'bracket':  # horizontal brace under/over x0..x1 at y
        x0, x1, y, s = it['x0'], it['x1'], it['y'], it.get('dir', 1)
        d.line([x0, y, x0, y + 22 * s, x1, y + 22 * s, x1, y], fill=col('quiet'), width=5, joint='curve')
        f = font(it.get('size', 48), it.get('weight', 'semibold'))
        tw = f.getlength(it['text'])
        ty = y + 40 if s > 0 else y - 22 - 40 - it.get('size', 48)
        d.text(((x0 + x1) / 2 - tw / 2, ty), it['text'], font=f, fill=col(it.get('color', 'ink')))
    elif kind == 'image':  # transparent PNG, fades and slides in like other items
        src = _IMG.get(it['src'])
        if src is None:
            src = Image.open(it['src']).convert('RGBA')
            w0 = it.get('w', src.width)
            src = src.resize((w0, int(src.height * w0 / src.width)), Image.LANCZOS)
            _IMG[it['src']] = src
        im = src
        if a < 1:
            al = im.getchannel('A').point(lambda v: int(v * a))
            im = im.copy(); im.putalpha(al)
        img.alpha_composite(im, (int(it['x']), int(it['y'] + dy)))
    elif kind == 'leaf':  # square with quarter circles centred at B (top-right) and D (bottom-left)
        x0, y0, s = it['x'], it['y'], it['s']
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        ld.pieslice([x0 + s - s, y0 - s, x0 + s + s, y0 + s], 90, 180, fill=rgba('blue', 0.30 * a))
        lay2 = Image.new('RGBA', img.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay2).pieslice([x0 - s, y0 + s - s, x0 + s, y0 + s + s], 270, 360, fill=rgba('orange', 0.30 * a))
        img.alpha_composite(lay)
        img.alpha_composite(lay2)
        d = ImageDraw.Draw(img)
        d.rectangle([x0, y0, x0 + s, y0 + s], outline=col('ink'), width=5)
        d.arc([x0, y0 - s, x0 + 2 * s, y0 + s], 90, 180, fill=col('ink'), width=7)
        d.arc([x0 - s, y0, x0 + s, y0 + 2 * s], 270, 360, fill=col('ink'), width=7)
        fl = font(44, 'semibold')
        for txt, (tx, ty) in [('A', (x0 - 50, y0 - 30)), ('B', (x0 + s + 18, y0 - 30)),
                              ('C', (x0 + s + 18, y0 + s - 20)), ('D', (x0 - 50, y0 + s - 20))]:
            d.text((tx, ty), txt, font=fl, fill=col('ink'))
        fs = font(44, 'medium')
        d.text((x0 + s / 2 - fs.getlength(it.get('side', '10 cm')) / 2, y0 + s + 24), it.get('side', '10 cm'), font=fs, fill=col('quiet'))


def paint(img, it, p, accent):
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
    draw_item(layer, it, p, accent)
    img.alpha_composite(layer)


def text_height(it):
    f = font(it.get('size', 56), it.get('weight', 'regular'))
    return len(wrap(it['text'], f, it.get('maxw', 900))) * int(it.get('size', 56) * it.get('lh', 1.2))


def render_scene(scene, accent, brand, path):
    dur = scene['dur']
    frames = int(round(dur * FPS))
    base = Image.new('RGBA', (W, H), rgba('bg'))
    bd = ImageDraw.Draw(base)
    if brand:
        f = font(34, 'bold')
        bd.text(((W - f.getlength(brand)) / 2, 150), brand, font=f, fill=rgba(accent, 0.9))
    items = sorted(scene['items'], key=lambda it: it.get('t', 0))
    settled = base.copy()
    baked = set()
    tmp = path[:-4] + '.part.mp4'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
           '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
           '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(frames):
        t = fi / FPS
        for idx, it in enumerate(items):
            if 'until' in it:
                continue
            if idx not in baked and t >= it.get('t', 0) + it.get('ramp', RAMP):
                paint(settled, it, 1.0, accent)
                baked.add(idx)
        frame = settled.copy()
        for idx, it in enumerate(items):
            t0 = it.get('t', 0)
            if idx not in baked and t >= t0 and t < it.get('until', 1e9):
                r = it.get('ramp', RAMP)
                paint(frame, it, 1.0 if r <= 0 else min(1.0, (t - t0) / r), accent)
        # fade the whole scene out in its last 0.25 s
        tail = dur - t
        if scene.get('fade_out', True) and tail < 0.25:
            frame = Image.blend(frame, base, 1 - tail / 0.25)
        proc.stdin.write(frame.convert('RGB').tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError('ffmpeg failed on ' + path)
    os.replace(tmp, path)


def render_video(v, out_dir):
    accent = v.get('accent', 'green')
    work = os.path.join(out_dir, '_scenes', v['id'])
    os.makedirs(work, exist_ok=True)
    parts = []
    for i, sc in enumerate(v['scenes']):
        p = os.path.join(work, f'scene{i:02d}.mp4')
        render_scene(sc, accent, v.get('brand', ''), p)
        parts.append(p)
    lst = os.path.join(work, 'list.txt')
    with open(lst, 'w') as fh:
        fh.writelines(f"file '{os.path.abspath(p)}'\n" for p in parts)
    final = os.path.join(out_dir, v['id'] + '.mp4')
    tmp = final[:-4] + '.part.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst,
                    '-c', 'copy', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, final)
    return final


def still(v, scene_idx, t, path):
    """Draw one frame (for checking layouts) without encoding."""
    accent = v.get('accent', 'green')
    sc = v['scenes'][scene_idx]
    img = Image.new('RGBA', (W, H), rgba('bg'))
    if v.get('brand'):
        f = font(34, 'bold')
        ImageDraw.Draw(img).text(((W - f.getlength(v['brand'])) / 2, 150), v['brand'], font=f, fill=rgba(accent, 0.9))
    for it in sc['items']:
        if it.get('t', 0) <= t < it.get('until', 1e9):
            r = it.get('ramp', RAMP)
            paint(img, it, 1.0 if r <= 0 else min(1.0, (t - it.get('t', 0)) / r), accent)
    img.convert('RGB').save(path)


if __name__ == '__main__':
    spec_path, out_dir = sys.argv[1], sys.argv[2]
    only = set(sys.argv[3:])
    os.makedirs(out_dir, exist_ok=True)
    videos = json.load(open(spec_path))
    for v in videos:
        if only and v['id'] not in only:
            continue
        print('rendered', render_video(v, out_dir), flush=True)
