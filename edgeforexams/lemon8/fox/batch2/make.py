import json, html, os
F="/tmp/fonts/node_modules/@fontsource"
E=html.escape
FONTS=f"""
@font-face{{font-family:Inter;font-weight:400;src:url(file://{F}/inter/files/inter-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:600;src:url(file://{F}/inter/files/inter-latin-600-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:800;src:url(file://{F}/inter/files/inter-latin-800-normal.woff2)}}
@font-face{{font-family:Serif;font-weight:600;src:url(file://{F}/source-serif-4/files/source-serif-4-latin-600-normal.woff2)}}
@font-face{{font-family:Serif;font-weight:700;src:url(file://{F}/source-serif-4/files/source-serif-4-latin-700-normal.woff2)}}
"""
CSS = FONTS + """
*{box-sizing:border-box}
body{margin:0;width:1080px;height:1440px;background:#f6f3ec;color:#13233f;font-family:Inter;position:relative;overflow:hidden}
.top{position:absolute;top:56px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center}
.brand{display:flex;align-items:center;gap:14px;font-weight:800;font-size:30px;letter-spacing:-.01em}
.tag{border:2px solid #13233f;border-radius:999px;padding:10px 22px;font-weight:600;font-size:24px}
.rule{position:absolute;top:128px;left:72px;right:72px;border-top:2px solid #d8d1c2}
.kicker{font-weight:800;font-size:26px;letter-spacing:.16em;color:#1b3a8a;text-transform:uppercase}
h1{font-family:Serif;font-weight:700;font-size:66px;line-height:1.12;margin:18px 0 0;letter-spacing:-.01em}
h2{font-family:Serif;font-weight:700;font-size:84px;line-height:1.05;margin:14px 0 0}
p{font-size:34px;line-height:1.45;margin:22px 0 0}
.opts{display:flex;gap:24px;margin-top:40px}
.opt{flex:1;background:#fff;border:2px solid #d8d1c2;border-radius:16px;padding:26px 30px;font-size:44px;font-weight:600}
.opt b{color:#1b3a8a;margin-right:14px}
.fox{position:absolute}
.foot{position:absolute;bottom:56px;left:72px;right:72px;display:flex;justify-content:space-between;font-size:26px;color:#5a6478;font-weight:600}
.ans{display:inline-block;background:#13233f;color:#f6f3ec;border-radius:16px;padding:18px 34px;font-family:Serif;font-weight:700;font-size:80px;margin-top:22px}
.card{background:#fff;border:2px solid #d8d1c2;border-radius:16px;padding:30px 34px;margin-top:26px;font-size:33px;line-height:1.42}
.card .n{font-family:Serif;font-weight:700;color:#1b3a8a;font-size:40px;margin-right:10px}
.url{font-family:Serif;font-weight:700;font-size:78px;color:#1b3a8a;margin-top:18px}
.pill{display:inline-block;background:#13233f;color:#f6f3ec;border-radius:999px;padding:12px 26px;font-size:28px;font-weight:600;margin-top:26px}
"""
MARK='<svg viewBox="0 0 120 120" width="40" height="40"><path d="M8 10H112L100 32H8Z" fill="#13233f"/><path d="M8 49H86L74 71H8Z" fill="#1b3a8a"/><path d="M8 88H112L100 110H8Z" fill="#13233f"/></svg>'
def page(tag, n, body):
    return f"""<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="top"><div class="brand">{MARK}Edge 4 Exams</div><div class="tag">{E(tag)}</div></div><div class="rule"></div>
{body}
<div class="foot"><span>Don't get tricked</span><span>{n}/4{' &nbsp;→' if n<4 else ''}</span></div></body></html>"""

POSTS = json.load(open('/tmp/l8b/posts.json'))
files=[]
for p in POSTS:
    k=p['key']; tag=p['tag']
    o=p['options']; ok=p['ok']
    opts="".join(f'<div class="opt"><b>{"AB"[i]}</b>{E(x)}</div>' for i,x in enumerate(o))
    s1=f'''<div style="position:absolute;top:190px;left:72px;right:72px">
<div class="kicker">Don't get tricked</div><h1>{E(p["q"])}</h1><div class="opts">{opts}</div></div>
<img class="fox" src="file:///tmp/l8b/fox-{p["fox"]}-t.png" style="width:480px;right:-10px;bottom:90px">
<div style="position:absolute;left:72px;bottom:150px;font-size:32px;font-weight:600;width:330px;line-height:1.35">Pick one, then swipe for the answer.</div>'''
    s2=f'''<div style="position:absolute;top:190px;left:72px;right:72px">
<div class="kicker">Gotcha?</div><p style="margin-top:14px;font-size:38px">{E(p["most"])}</p>
<div class="ans">{"AB"[ok]}. {E(o[ok])}</div><p>{E(p["why"])}</p></div>
<img class="fox" src="file:///tmp/l8/fox-wink-t.png" style="width:640px;left:-40px;bottom:80px">'''
    cards="".join(f'<div class="card"><span class="n">{i+1}.</span>{E(t)}</div>' for i,t in enumerate(p["more"]))
    s3=f'''<div style="position:absolute;top:190px;left:72px;right:72px">
<div class="kicker">Two more tricks</div><h1 style="font-size:58px">{E(p["more_h"])}</h1>{cards}</div>
<img class="fox" src="file:///tmp/l8b/fox-{p["fox"]}-t.png" style="width:420px;right:-20px;bottom:90px">'''
    s4=f'''<div style="position:absolute;top:190px;left:72px;right:72px">
<div class="kicker">Didn't fall for it?</div><h1>{E(p["cta"])}</h1>
<div class="url">edge4exams.com</div><div class="pill">Free · worked answers · no sign-up</div>
<p style="font-size:28px;color:#5a6478">Original questions. Independent study aid, not affiliated with {E(p["org"])}.</p></div>
<img class="fox" src="file:///tmp/l8/fox-shrug-t.png" style="width:620px;left:230px;bottom:90px">'''
    for n,b in enumerate([s1,s2,s3,s4],1):
        fn=f"/tmp/l8b/out/{k}-{n}.html"; open(fn,'w').write(page(tag,n,b)); files.append(fn)
print(" ".join(files))
