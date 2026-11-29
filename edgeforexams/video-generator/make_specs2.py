import json
import make_specs as M  # reuse helpers (re-writes videos.json for batch 1, harmless)
from make_specs import hook, steps, title, P6, PL, PL_NOTE, B

def pace(videos):
    for v in videos:
        new = []
        for i, sc in enumerate(v['scenes']):
            if i < len(v['scenes']) - 1:
                for it in sc['items']:
                    it['t'] = round(it.get('t', 0) * M.SLOW, 2)
                last = max(it.get('t', 0) for it in sc['items'])
                has_q = i == 0 and any(it['type'] == 'panel' for it in sc['items'])
                words = sum(len(it.get('text', '').split()) for it in sc['items'])
                sc['dur'] = round(max(sc['dur'] * 1.5, last + 2.8, words / 3.2 + 1.5 if has_q else 0), 1)
            new.append(sc)
            if i == 0 and v.get('pause'):
                new += M.pause_scenes()
        v['scenes'] = new
    return videos

def lines(head, rows, dur=6.0, y=520, gap=125, size=54):
    items = [title(head)] if head else []
    t = 0.3
    for r in rows:
        txt, extra = (r, {}) if isinstance(r, str) else r
        it = {"type": "text", "text": txt, "y": y, "size": size, "weight": "semibold", "maxw": 920, "t": t}
        it.update(extra)
        items.append(it)
        y += gap; t += 0.7
    return {"dur": dur, "items": items}

ACC = {"color": "accent", "weight": "black", "size": 96}
QUIET = {"color": "quiet", "weight": "regular", "size": 44}
v = []

v.append({"id": "p6-06-age", "accent": "yellow", "brand": B, "pause": True, "scenes": [
    hook("Can you solve this without algebra?", "Mr Tan is 42. His son is 10. In how many years will Mr Tan be 3 times as old?", 54),
    {"dur": 5.5, "items": [title("The age gap never changes"),
        {"type": "bar", "x": 380, "y": 640, "units": 1, "u": 190, "label": "Son", "color": "yellow", "t": 0.4},
        {"type": "bar", "x": 380, "y": 800, "units": 3, "u": 190, "label": "Mr Tan", "color": "blue", "t": 1.0},
        {"type": "bracket", "x0": 570, "x1": 950, "y": 910, "text": "gap = 32 years", "t": 1.8}]},
    steps(["2 units = 32", "1 unit = 16 (son's age then)", "16 − 10"], "6 years"),
    P6()]})

v.append({"id": "p6-07-penalty", "accent": "yellow", "brand": B, "pause": True, "scenes": [
    hook("The quiz question that tricks smart kids", "20 questions. +5 for each right answer, −2 for each wrong one. Zara scores 72. How many did she get wrong?", 52),
    steps(["If all right: 20 × 5 = 100", "She lost 100 − 72 = 28", "Each wrong loses 5 + 2 = 7", "28 ÷ 7"], "4 wrong", dur=6.5),
    P6()]})

v.append({"id": "p6-08-equal-fractions", "accent": "yellow", "brand": B, "pause": True, "scenes": [
    hook("Don't use 2 and 3 as the ratio here", "2/3 of Ali's money = 3/4 of Bala's money. Together they have $340. How much does Ali have?", 52),
    {"dur": 6.0, "items": [title("Make the tops equal"),
        {"type": "bar", "x": 300, "y": 640, "units": 6, "u": 70, "label": "Ali", "color": "blue", "t": 0.4},
        {"type": "bar", "x": 720, "y": 640, "units": 3, "u": 70, "color": "grey", "t": 0.8},
        {"type": "bar", "x": 300, "y": 800, "units": 6, "u": 70, "label": "Bala", "color": "orange", "t": 1.3},
        {"type": "bar", "x": 720, "y": 800, "units": 2, "u": 70, "color": "grey", "t": 1.7},
        {"type": "text", "text": "Equal parts: 6 units each", "y": 960, "size": 54, "weight": "bold", "color": "accent", "t": 2.3}]},
    steps(["Ali 9 units, Bala 8 units", "17 units = $340, 1 unit = $20", "Ali = 9 × $20"], "$180"),
    P6()]})

v.append({"id": "p6-09-patterns", "accent": "yellow", "brand": B, "pause": True, "scenes": [
    hook("Figure 20? Don't draw 20 figures", "Figure 1 uses 4 sticks. Figure 2 uses 7. Figure 3 uses 10. How many sticks in Figure 20?", 54),
    lines("Find what's added each time", ["4 → 7 → 10", ("+3 every figure", {"color": "accent", "weight": "bold"}), "Sticks = 3 × figure + 1"]),
    steps(["3 × 20 + 1"], "61 sticks", dur=4.5),
    P6()]})

v.append({"id": "p6-10-equal-stage", "accent": "yellow", "brand": B, "pause": True, "scenes": [
    hook("They spend different amounts and end up equal", "Ali has 3 times as much money as Ben. Ali spends $50 and Ben spends $10. Now they have the same. How much did Ali have?", 50),
    {"dur": 5.5, "items": [title("Both end at the same line"),
        {"type": "bar", "x": 300, "y": 640, "units": 3, "u": 200, "label": "Ali", "color": "blue", "t": 0.4},
        {"type": "bar", "x": 300, "y": 800, "units": 1, "u": 200, "label": "Ben", "color": "yellow", "t": 1.0},
        {"type": "text", "text": "3 units − $50 = 1 unit − $10", "y": 970, "size": 56, "weight": "bold", "color": "accent", "t": 1.8}]},
    steps(["2 units = $50 − $10 = $40", "1 unit = $20", "Ali = 3 × $20"], "$60"),
    P6()]})

v.append({"id": "p6-11-clue-words", "accent": "yellow", "brand": B, "scenes": [
    {"dur": 3.5, "items": [{"type": "text", "text": "Spot the clue word, pick the method", "y": 600, "size": 88, "weight": "black", "maxw": 920, "lh": 1.1, "t": 0}]},
    lines(None, [("\"gave to\"", QUIET), ("Constant Total", {"color": "accent", "weight": "bold", "size": 64}),
                 ("\"of the remainder\"", QUIET), ("Remainder Concept", {"color": "accent", "weight": "bold", "size": 64})], dur=6.5, y=480, gap=115),
    lines(None, [("\"years older\"", QUIET), ("Constant Difference", {"color": "accent", "weight": "bold", "size": 64}),
                 ("\"left over… short of\"", QUIET), ("Excess & Shortage", {"color": "accent", "weight": "bold", "size": 64})], dur=6.5, y=480, gap=115),
    P6()]})

v.append({"id": "planner-06-bonus-cpf", "accent": "green", "brand": B, "scenes": [
    M.hook("How much CPF comes off your bonus?"),
    lines("A $20,000 bonus", ["A $7,500 salary uses $90,000", "of the $102,000 yearly cap", ("So only $12,000 of the bonus gets CPF", {"color": "accent", "weight": "bold"})], dur=6.5),
    steps(["You pay 20% × $12,000"], "$2,400", dur=4.5),
    dict(PL(), items=PL()["items"] + [PL_NOTE])]})

v.append({"id": "planner-07-parents-topup", "accent": "green", "brand": B, "scenes": [
    M.hook("Top up your parents' CPF, cut your own tax"),
    lines("Cash top-up tax relief", ["Your own CPF: up to $8,000", "Your family's CPF: another $8,000", ("Top-ups that get government matching grants don't count", QUIET)], dur=6.5),
    lines(None, [("At a 7% tax rate, $8,000 saves about", {"weight": "semibold"}), ("$560", {"color": "accent", "weight": "black", "size": 130}), ("Money must reach CPF by 31 Dec", QUIET)], dur=5.0, y=560, gap=150),
    dict(PL(), items=PL()["items"] + [PL_NOTE])]})

v.append({"id": "planner-08-foreigner-srs", "accent": "green", "brand": B, "scenes": [
    M.hook("On an Employment Pass? Your SRS cap is $35,700"),
    lines("Example: $10,000 a month", ["Tax resident, no CPF", ("Tax: about $7,835", {"weight": "bold"}), "Put $35,700 into SRS"], dur=6.0),
    lines(None, [("Tax saved", {"weight": "semibold"}), ("about $4,106", {"color": "accent", "weight": "black", "size": 120}), ("Citizens and PRs: cap is $15,300", QUIET)], dur=5.0, y=560, gap=150),
    dict(PL(), items=PL()["items"] + [PL_NOTE])]})

v.append({"id": "planner-09-relief-cap", "accent": "green", "brand": B, "scenes": [
    M.hook("There's an $80,000 limit on ALL your tax reliefs"),
    lines("What counts", ["Your CPF contributions", "SRS and CPF top-ups", "Parent, NSman, child reliefs…", ("All share one $80,000 cap", {"color": "accent", "weight": "bold"})], dur=6.5),
    lines(None, [("Past the cap, extra SRS saves no tax", {"weight": "bold", "size": 60}), ("Check your room before you top up", QUIET)], dur=4.5, y=600, gap=170),
    dict(PL(), items=PL()["items"] + [PL_NOTE])]})

v.append({"id": "planner-10-medisave-cap", "accent": "green", "brand": B, "scenes": [
    M.hook("Your MediSave stops filling at $79,000. Then what?"),
    lines("Basic Healthcare Sum, 2026", [("$79,000", {"color": "accent", "weight": "black", "size": 120}), "Once you reach it, extra MediSave money flows to your SA", ("or your Retirement Account if you're 55+", QUIET)], dur=6.5, gap=150),
    dict(PL(), items=PL()["items"] + [PL_NOTE])]})

for x in v:
    for sc in x['scenes'][:-1]:
        for it in sc['items']:
            if it.get('y') == 400 and it.get('weight') == 'bold':
                it['size'] = 58; it['maxw'] = 960
pace(v)
json.dump(v, open('videos2.json', 'w'), indent=1, ensure_ascii=False)
print([(x['id'], round(sum(s['dur'] for s in x['scenes']), 1)) for x in v])
