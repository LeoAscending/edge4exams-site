"""Original Edge 4 Exams otter mascot ("Ollie"), drawn as SVG in brand colours.
Poses: wave, think, point, cheer. Usage: python3 otter.py  -> otter-*.svg"""
TEAL, TEAL_D, CREAM, GOLD, INK, PINK = "#0f6e6e", "#0b5a5a", "#fbf6e9", "#f5c542", "#0f2a2a", "#f2a7a0"

def otter(pose="wave"):
    # arms: (left, right) as SVG paths drawn behind/in front of the body
    arms = {
        "wave":  ('<path d="M128 250 Q96 268 104 300" />', '<path d="M272 250 Q318 214 312 166" />', (312, 160)),
        "think": ('<path d="M128 250 Q96 268 104 300" />', '<path d="M268 252 Q246 224 226 206" />', None),
        "point": ('<path d="M128 250 Q96 268 104 300" />', '<path d="M272 250 Q318 240 352 214" />', (356, 210)),
        "cheer": ('<path d="M130 246 Q92 206 98 160" />', '<path d="M270 246 Q308 206 302 160" />', None),
    }[pose]
    la, ra, paw = arms
    eyes = ('<path d="M162 168 q12 -12 24 0" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round"/>'
            '<path d="M214 168 q12 -12 24 0" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round"/>' % (INK, INK)
            if pose == "cheer" else
            f'<circle cx="174" cy="166" r="11" fill="{INK}"/><circle cx="226" cy="166" r="11" fill="{INK}"/>'
            f'<circle cx="178" cy="162" r="3.5" fill="#fff"/><circle cx="230" cy="162" r="3.5" fill="#fff"/>')
    if pose == "think":
        eyes = (f'<circle cx="178" cy="160" r="11" fill="{INK}"/><circle cx="230" cy="160" r="11" fill="{INK}"/>'
                f'<circle cx="181" cy="156" r="3.5" fill="#fff"/><circle cx="233" cy="156" r="3.5" fill="#fff"/>')
    mouth = {"cheer": f'<path d="M184 212 q16 22 32 0 z" fill="{INK}"/><path d="M190 218 q10 9 20 0" fill="{PINK}"/>',
             "think": f'<path d="M190 214 q10 -4 20 2" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'}.get(
             pose, f'<path d="M186 210 q14 12 28 0" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    extra = ""
    if pose == "think":
        extra = (f'<circle cx="300" cy="118" r="9" fill="{GOLD}"/><circle cx="322" cy="92" r="13" fill="{GOLD}"/>'
                 f'<text x="352" y="74" font-family="Arial Black,Arial" font-weight="900" font-size="54" fill="{GOLD}">?</text>')
    if pose == "cheer":
        extra = "".join(f'<path d="M{x} {y} l6 -16 l6 16 l16 6 l-16 6 l-6 16 l-6 -16 l-16 -6 z" fill="{GOLD}"/>'
                        for x, y in [(70, 120), (318, 110), (340, 210)])
    pencil = ""
    if pose in ("wave", "point"):
        pencil = (f'<g transform="translate(98 300) rotate(-35)"><rect x="-8" y="-62" width="16" height="62" rx="3" fill="{GOLD}"/>'
                  f'<rect x="-8" y="-70" width="16" height="10" rx="3" fill="{PINK}"/><path d="M-8 0 L0 16 L8 0 z" fill="{CREAM}"/>'
                  f'<path d="M-3 10 L0 16 L3 10 z" fill="{INK}"/></g>')
    paw_dot = f'<circle cx="{paw[0]}" cy="{paw[1]}" r="17" fill="{TEAL}"/>' if paw else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
<g stroke-linecap="round">
 <path d="M160 300 Q120 372 30 368 Q40 360 70 352 Q112 340 128 290 z" fill="{TEAL_D}"/>
 <g stroke="{TEAL}" stroke-width="34" fill="none">{la}</g>
 <ellipse cx="200" cy="268" rx="82" ry="92" fill="{TEAL}"/>
 <ellipse cx="200" cy="284" rx="54" ry="66" fill="{CREAM}"/>
 <ellipse cx="160" cy="356" rx="30" ry="16" fill="{TEAL_D}"/><ellipse cx="240" cy="356" rx="30" ry="16" fill="{TEAL_D}"/>
 <circle cx="130" cy="140" r="13" fill="{TEAL}"/><circle cx="270" cy="140" r="13" fill="{TEAL}"/>
 <circle cx="130" cy="140" r="6" fill="{TEAL_D}"/><circle cx="270" cy="140" r="6" fill="{TEAL_D}"/>
 <ellipse cx="200" cy="176" rx="90" ry="62" fill="{TEAL}"/>
 <ellipse cx="200" cy="198" rx="58" ry="34" fill="{CREAM}"/>
 {eyes}
 <ellipse cx="200" cy="190" rx="13" ry="9" fill="{INK}"/>
 {mouth}
 <g stroke="{INK}" stroke-width="3" opacity=".7"><path d="M170 196 l-44 -8"/><path d="M170 204 l-44 4"/><path d="M230 196 l44 -8"/><path d="M230 204 l44 4"/></g>
 <circle cx="158" cy="210" r="8" fill="{PINK}" opacity=".6"/><circle cx="242" cy="210" r="8" fill="{PINK}" opacity=".6"/>
 <g stroke="{TEAL}" stroke-width="34" fill="none">{ra}</g>
 {paw_dot}
 <path d="M168 238 l32 12 l32 -12 l-6 20 l-26 8 l-26 -8 z" fill="{GOLD}"/>
 <text x="200" y="262" text-anchor="middle" font-family="Arial Black,Arial" font-weight="900" font-size="22" fill="{INK}">4</text>
 {pencil}{extra}
</g></svg>'''

if __name__ == "__main__":
    for p in ["wave", "think", "point", "cheer"]:
        open(f"otter-{p}.svg", "w").write(otter(p))
    html = '<html><body style="margin:0;background:#fff;display:flex">' + "".join(
        f'<div style="text-align:center;font:600 20px Arial"><img src="otter-{p}.svg" width="300"><br>{p}</div>' for p in ["wave", "think", "point", "cheer"]) + "</body></html>"
    open("otter-sheet.html", "w").write(html)
    print("ok")
