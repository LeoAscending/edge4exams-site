import json
B = 'EDGE 4 EXAMS SG'

def hook(title, question=None, qsize=44):
    items = [{"type": "text", "text": title, "y": 430 if question else 640, "size": 84, "weight": "black", "maxw": 920, "lh": 1.12, "t": 0}]
    if question:
        q = {"type": "text", "text": question, "x": 115, "y": 925, "size": qsize, "align": "left", "maxw": 850, "lh": 1.3, "t": 0.9}
        import render
        items += [{"type": "panel", "x": 70, "y": 880, "w": 940, "h": render.text_height(q) + 80, "t": 0.7}, q]
    return {"dur": 4.5 if question else 3.5, "items": items}

def steps(lines, answer, dur=5.5):
    items, y, t = [], 520, 0.2
    for ln in lines:
        items.append({"type": "text", "text": ln, "y": y, "size": 58, "weight": "semibold", "maxw": 920, "t": t})
        y += 130; t += 0.7
    items.append({"type": "text", "text": answer, "y": y + 30, "size": 116, "weight": "black", "color": "accent", "maxw": 940, "t": t + 0.1})
    return {"dur": dur, "items": items}

def cta(name, sub):
    return {"dur": 4.0, "fade_out": False, "items": [
        {"type": "text", "text": name, "y": 600, "size": 78, "weight": "black", "maxw": 920, "lh": 1.1, "t": 0},
        {"type": "text", "text": sub, "y": 840, "size": 44, "color": "quiet", "maxw": 900, "t": 0.4},
        {"type": "pill", "text": "Free sample + full pack: link in bio", "y": 1010, "size": 40, "t": 0.9},
        {"type": "text", "text": "Edge 4 Exams SG", "y": 1250, "size": 38, "color": "quiet", "t": 1.2}]}

P6 = lambda: cta("P6 Math Heuristics Pack", "27 methods · bar models · answer key")
PL = lambda: cta("SG CPF, SRS & Tax Planner", "Type your salary. See your CPF and tax saving.")
PL_NOTE = {"type": "text", "text": "Estimates only. Not financial advice.", "y": 1420, "size": 34, "color": "quiet", "t": 1.4}

def title(text, y=400):
    return {"type": "text", "text": text, "y": y, "size": 66, "weight": "bold", "maxw": 920, "t": 0}

videos = []

# ---------- P6 ----------
videos.append({"id": "p6-01-part-whole", "accent": "yellow", "brand": B, "scenes": [
    hook("Can your P6 child solve this?", "Ali has 3 times as many stickers as Ben. Together they have 80. How many does Ali have?", 52),
    {"dur": 5.0, "items": [title("Draw the model first"),
        {"type": "bar", "x": 300, "y": 640, "units": 3, "u": 210, "label": "Ali", "color": "blue", "t": 0.5},
        {"type": "bar", "x": 300, "y": 800, "units": 1, "u": 210, "label": "Ben", "color": "yellow", "t": 1.2},
        {"type": "text", "text": "4 units = 80 stickers", "y": 1010, "size": 60, "weight": "bold", "color": "accent", "t": 2.0}]},
    steps(["4 units = 80", "1 unit = 80 ÷ 4 = 20", "Ali = 3 × 20"], "60 stickers"),
    P6()]})

videos.append({"id": "p6-02-constant-total", "accent": "yellow", "brand": B, "scenes": [
    hook("Looks hard. It isn't.", "Peter : Sam = 5 : 3\nPeter gives Sam 24 marbles.\nNow it's 3 : 5.\nHow many did Peter have?", 54),
    {"dur": 6.0, "items": [title("Same total: 8 units"),
        {"type": "text", "text": "Blue = Peter · Orange = Sam", "y": 500, "size": 40, "color": "quiet", "t": 0.2},
        {"type": "bar", "x": 300, "y": 640, "units": 5, "u": 80, "label": "Before", "color": "blue", "t": 0.5},
        {"type": "bar", "x": 700, "y": 640, "units": 3, "u": 80, "color": "orange", "t": 0.9},
        {"type": "bar", "x": 300, "y": 860, "units": 3, "u": 80, "label": "After", "color": "blue", "t": 1.7},
        {"type": "bar", "x": 540, "y": 860, "units": 5, "u": 80, "color": "orange", "t": 2.1},
        {"type": "text", "text": "Peter gave away 2 units", "y": 1060, "size": 58, "weight": "bold", "color": "accent", "t": 2.9}]},
    steps(["2 units = 24", "1 unit = 12", "Peter at first = 5 × 12"], "60 marbles"),
    P6()]})

videos.append({"id": "p6-03-remainder", "accent": "yellow", "brand": B, "scenes": [
    hook("One word makes this tricky", "Mrs Lim spends 1/4 of her money, then 2/3 of what's left. She has $60 left. How much did she start with?", 52),
    {"dur": 6.0, "items": [title("Split only the remainder"),
        {"type": "bar", "x": 150, "y": 680, "units": 1, "u": 200, "color": "pink", "t": 0.3, "inside": [{"at": 0.5, "text": "Bag"}]},
        {"type": "bracket", "x0": 350, "x1": 950, "y": 650, "dir": -1, "text": "remainder = 3 units", "t": 1.0},
        {"type": "bar", "x": 350, "y": 680, "units": 2, "u": 200, "color": "orange", "t": 1.6, "inside": [{"at": 0.5, "text": "Shoes"}, {"at": 1.5, "text": "Shoes"}]},
        {"type": "bar", "x": 750, "y": 680, "units": 1, "u": 200, "color": "green", "t": 2.3, "inside": [{"at": 0.5, "text": "$60"}]},
        {"type": "text", "text": "2/3 of the remainder is NOT 2/3 of the total", "y": 920, "size": 46, "color": "quiet", "maxw": 900, "t": 3.0}]},
    steps(["1 unit = $60", "Her money = 4 units", "4 × $60"], "$240"),
    P6()]})

videos.append({"id": "p6-04-excess-shortage", "accent": "yellow", "brand": B, "scenes": [
    hook("Can you solve this in your head?", "5 sweets each: 12 left over.\n7 sweets each: 8 short.\nHow many pupils?", 56),
    {"dur": 6.0, "items": [title("Find the gap"),
        {"type": "text", "text": "5 each", "x": 120, "y": 560, "size": 44, "weight": "semibold", "align": "left", "t": 0.3},
        {"type": "stack", "x": 120, "y": 630, "segments": [{"w": 500, "color": "blue", "text": "5 × pupils", "sub": "given out"}, {"w": 120, "color": "green", "text": "12", "sub": "left"}], "t": 0.5},
        {"type": "text", "text": "7 each", "x": 120, "y": 860, "size": 44, "weight": "semibold", "align": "left", "t": 1.4},
        {"type": "stack", "x": 120, "y": 930, "segments": [{"w": 620, "color": "blue", "text": "7 × pupils", "sub": "what she has"}, {"w": 80, "color": "pink", "text": "8", "sub": "short"}], "t": 1.6},
        {"type": "text", "text": "Gap = 12 + 8 = 20 sweets", "y": 1200, "size": 60, "weight": "bold", "color": "accent", "t": 2.6}]},
    steps(["Each pupil gets 2 more", "20 ÷ 2"], "10 pupils"),
    P6()]})

videos.append({"id": "p6-05-leaf", "accent": "yellow", "brand": B, "scenes": [
    {"dur": 4.5, "items": [
        {"type": "text", "text": "Can you find the leaf?", "y": 300, "size": 84, "weight": "black", "maxw": 920, "t": 0},
        {"type": "leaf", "x": 330, "y": 520, "s": 420, "side": "10 cm", "t": 0.3},
        {"type": "text", "text": "Two quarter circles in a square. π = 3.14", "y": 1110, "size": 46, "color": "quiet", "maxw": 900, "t": 0.8}]},
    {"dur": 5.5, "items": [
        {"type": "leaf", "x": 290, "y": 420, "s": 500, "side": "10 cm", "t": 0.3},
        {"type": "text", "text": "The leaf is where the two quarter circles overlap", "y": 1060, "size": 48, "maxw": 900, "t": 1.3}]},
    {"dur": 6.0, "items": [
        {"type": "text", "text": "1 quarter circle = 78.5 cm²", "y": 480, "size": 56, "weight": "semibold", "t": 0.2},
        {"type": "text", "text": "2 quarter circles = 157 cm²", "y": 610, "size": 56, "weight": "semibold", "t": 0.9},
        {"type": "text", "text": "That covers the square and counts the leaf twice", "y": 740, "size": 46, "color": "quiet", "maxw": 900, "t": 1.6},
        {"type": "text", "text": "157 − 100 = 57", "y": 940, "size": 72, "weight": "bold", "t": 2.4},
        {"type": "text", "text": "Leaf = 57 cm²", "y": 1080, "size": 110, "weight": "black", "color": "accent", "t": 3.0}]},
    P6()]})

# ---------- Planner ----------
videos.append({"id": "planner-01-alex-tax", "accent": "green", "brand": B, "scenes": [
    {"dur": 3.5, "items": [
        {"type": "text", "text": "You can still cut your tax", "y": 560, "size": 92, "weight": "black", "maxw": 920, "lh": 1.1, "t": 0},
        {"type": "text", "text": "before 31 Dec", "y": 790, "size": 92, "weight": "black", "color": "accent", "t": 0.4},
        {"type": "text", "text": "Here's how Alex did it", "y": 980, "size": 50, "color": "quiet", "t": 1.2}]},
    {"dur": 4.5, "items": [title("Alex, 32"),
        {"type": "text", "text": "$7,500 a month + $15,000 bonus", "y": 500, "size": 48, "color": "quiet", "t": 0.3},
        {"type": "text", "text": "Tax with no planning", "y": 720, "size": 52, "t": 0.9},
        {"type": "text", "text": "$3,764", "y": 820, "size": 140, "weight": "black", "t": 1.3}]},
    {"dur": 5.5, "items": [title("Step 1"),
        {"type": "text", "text": "$10,000 into SRS", "y": 540, "size": 58, "weight": "semibold", "t": 0.3},
        {"type": "text", "text": "$8,000 into his own CPF", "y": 660, "size": 58, "weight": "semibold", "t": 0.9},
        {"type": "text", "text": "Tax drops to", "y": 850, "size": 50, "color": "quiet", "t": 1.7},
        {"type": "text", "text": "$2,342", "y": 930, "size": 130, "weight": "black", "color": "accent", "t": 2.1}]},
    {"dur": 5.5, "items": [title("Step 2"),
        {"type": "text", "text": "He still had $13,300 of relief room left", "y": 520, "size": 52, "maxw": 900, "t": 0.3},
        {"type": "text", "text": "$5,300 more SRS", "y": 730, "size": 56, "weight": "semibold", "t": 1.1},
        {"type": "text", "text": "$8,000 to a family member's CPF", "y": 840, "size": 56, "weight": "semibold", "maxw": 920, "t": 1.6},
        {"type": "text", "text": "saves $931 more", "y": 1040, "size": 100, "weight": "black", "color": "accent", "t": 2.4}]},
    {"dur": 3.5, "items": [
        {"type": "text", "text": "Total tax saved this year", "y": 640, "size": 60, "weight": "semibold", "t": 0},
        {"type": "text", "text": "$2,353", "y": 780, "size": 170, "weight": "black", "color": "accent", "t": 0.5}]},
    dict(PL(), items=PL()["items"] + [PL_NOTE])]})

videos.append({"id": "planner-02-where-cpf-goes", "accent": "green", "brand": B, "scenes": [
    hook("Earn $5,000 a month? Here's where your CPF goes"),
    {"dur": 5.0, "items": [title("Every month"),
        {"type": "text", "text": "You pay 20%: $1,000", "y": 560, "size": 60, "weight": "semibold", "t": 0.3},
        {"type": "text", "text": "Your boss adds 17%: $850", "y": 690, "size": 60, "weight": "semibold", "t": 1.0},
        {"type": "text", "text": "Take-home pay", "y": 900, "size": 50, "color": "quiet", "t": 1.8},
        {"type": "text", "text": "$4,000", "y": 980, "size": 130, "weight": "black", "color": "accent", "t": 2.2}]},
    {"dur": 6.0, "items": [title("$1,850 goes into 3 accounts"),
        {"type": "stack", "x": 90, "y": 640, "h": 120, "segments": [
            {"w": 559, "color": "blue", "text": "$1,150", "sub": "Ordinary"},
            {"w": 146, "color": "orange", "text": "$300", "sub": "Special"},
            {"w": 195, "color": "green", "text": "$400", "sub": "MediSave"}], "t": 0.5},
        {"type": "text", "text": "Ordinary: housing and investments", "y": 940, "size": 46, "t": 1.8},
        {"type": "text", "text": "Special: retirement, earns 4%", "y": 1030, "size": 46, "t": 2.3},
        {"type": "text", "text": "MediSave: healthcare", "y": 1120, "size": 46, "t": 2.8},
        {"type": "text", "text": "2026 rates, age 35 and below", "y": 1300, "size": 36, "color": "quiet", "t": 3.2}]},
    dict(PL(), items=PL()["items"] + [PL_NOTE])]})

videos.append({"id": "planner-03-8000-ceiling", "accent": "green", "brand": B, "scenes": [
    hook("Earning above $8,000? Part of your pay gets no CPF"),
    {"dur": 4.5, "items": [title("Since 1 Jan 2026"),
        {"type": "text", "text": "CPF only counts the first", "y": 620, "size": 56, "t": 0.4},
        {"type": "text", "text": "$8,000 a month", "y": 730, "size": 120, "weight": "black", "color": "accent", "t": 1.0}]},
    {"dur": 6.0, "items": [title("On a $10,000 salary"),
        {"type": "text", "text": "You: 20% × $8,000 = $1,600", "y": 560, "size": 56, "weight": "semibold", "t": 0.3},
        {"type": "text", "text": "Employer: 17% × $8,000 = $1,360", "y": 690, "size": 56, "weight": "semibold", "maxw": 940, "t": 1.0},
        {"type": "text", "text": "Take-home pay", "y": 900, "size": 50, "color": "quiet", "t": 1.8},
        {"type": "text", "text": "$8,400", "y": 980, "size": 130, "weight": "black", "color": "accent", "t": 2.2},
        {"type": "text", "text": "Plus a $102,000 yearly cap that includes your bonus", "y": 1200, "size": 42, "color": "quiet", "maxw": 900, "t": 3.0}]},
    dict(PL(), items=PL()["items"] + [PL_NOTE])]})

videos.append({"id": "planner-04-srs-worth-it", "accent": "green", "brand": B, "scenes": [
    hook("Is SRS worth it? It depends on your tax bracket"),
    {"dur": 6.5, "items": [title("Put $15,300 into SRS"),
        {"type": "panel", "x": 90, "y": 540, "w": 900, "h": 230, "t": 0.4},
        {"type": "text", "text": "Chargeable income $55,000", "y": 580, "size": 46, "color": "quiet", "t": 0.6},
        {"type": "text", "text": "saves about $1,061", "y": 660, "size": 70, "weight": "black", "t": 0.9},
        {"type": "panel", "x": 90, "y": 820, "w": 900, "h": 230, "t": 1.6},
        {"type": "text", "text": "Chargeable income $100,000", "y": 860, "size": 46, "color": "quiet", "t": 1.8},
        {"type": "text", "text": "saves about $1,760", "y": 940, "size": 70, "weight": "black", "color": "accent", "t": 2.1}]},
    {"dur": 5.0, "items": [
        {"type": "text", "text": "Your saving ≈ your tax rate × what you put in", "y": 560, "size": 60, "weight": "bold", "maxw": 920, "t": 0.2},
        {"type": "text", "text": "Higher bracket, bigger saving", "y": 820, "size": 52, "color": "quiet", "t": 1.2},
        {"type": "text", "text": "Deadline: 31 Dec", "y": 960, "size": 90, "weight": "black", "color": "accent", "t": 2.0}]},
    dict(PL(), items=PL()["items"] + [PL_NOTE])]})

videos.append({"id": "planner-05-2027-rates", "accent": "green", "brand": B, "scenes": [
    hook("Aged 55 to 65? Your CPF rate goes up in 2027"),
    {"dur": 6.0, "items": [title("From 1 Jan 2027"),
        {"type": "text", "text": "Above 55 to 60", "y": 560, "size": 48, "color": "quiet", "t": 0.3},
        {"type": "text", "text": "34% → 35.5%", "y": 630, "size": 100, "weight": "black", "t": 0.6},
        {"type": "text", "text": "Above 60 to 65", "y": 840, "size": 48, "color": "quiet", "t": 1.4},
        {"type": "text", "text": "25% → 26%", "y": 910, "size": 100, "weight": "black", "t": 1.7}]},
    {"dur": 5.0, "items": [
        {"type": "text", "text": "The extra goes to your Retirement Account", "y": 560, "size": 60, "weight": "bold", "maxw": 920, "t": 0.2},
        {"type": "text", "text": "Your share rises too, so take-home dips slightly", "y": 820, "size": 50, "color": "quiet", "maxw": 900, "t": 1.2}]},
    dict(PL(), items=PL()["items"] + [PL_NOTE])]})

json.dump(videos, open('videos.json', 'w'), indent=1, ensure_ascii=False)
print(len(videos), 'videos')

# ---------- pacing pass: slower reveals, time to read, pause beat ----------
def pause_scenes():
    out = []
    for n in ['3', '2', '1']:
        out.append({"dur": 1.0, "fade_out": False, "items": [
            {"type": "panel", "x": 430, "y": 430, "w": 80, "h": 240, "r": 20, "color": "accent", "t": 0, "ramp": 0.01},
            {"type": "panel", "x": 570, "y": 430, "w": 80, "h": 240, "r": 20, "color": "accent", "t": 0, "ramp": 0.01},
            {"type": "text", "text": "PAUSE", "y": 740, "size": 120, "weight": "black", "t": 0, "ramp": 0.01},
            {"type": "text", "text": "Try it yourself first", "y": 900, "size": 56, "color": "quiet", "t": 0, "ramp": 0.01},
            {"type": "text", "text": n, "y": 1060, "size": 160, "weight": "black", "color": "accent", "t": 0, "ramp": 0.2}]})
    out[-1]["fade_out"] = True
    return out

SLOW = 1.7
for v in videos:
    new = []
    for i, sc in enumerate(v['scenes']):
        is_cta = i == len(v['scenes']) - 1
        if not is_cta:
            for it in sc['items']:
                it['t'] = round(it.get('t', 0) * SLOW, 2)
            last = max(it.get('t', 0) for it in sc['items'])
            has_q = any(it['type'] == 'panel' for it in sc['items']) and i == 0
            words = sum(len(it.get('text', '').split()) for it in sc['items'])
            read = words / 3.2  # seconds to read at a comfortable pace
            sc['dur'] = round(max(sc['dur'] * 1.5, last + 2.8, read + 1.5 if has_q else 0), 1)
        new.append(sc)
        if i == 0 and v['id'].startswith('p6'):
            new += pause_scenes()
    v['scenes'] = new

json.dump(videos, open('videos.json', 'w'), indent=1, ensure_ascii=False)
print('paced', [(v['id'], round(sum(s['dur'] for s in v['scenes']), 1)) for v in videos])
