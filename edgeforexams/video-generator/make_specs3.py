"""PSLE results-day batch: hook = 'PSLE results are out. Next year it's your P5 child.'"""
import json
import make_specs as M
from make_specs import hook, steps, title, cta, B

def intro():
    return {"dur": 3.2, "items": [
        {"type": "text", "text": "PSLE 2026 results are out.", "y": 560, "size": 80, "weight": "black", "maxw": 920, "lh": 1.12, "t": 0},
        {"type": "text", "text": "Next year, it's your P5 child.", "y": 820, "size": 64, "weight": "bold", "color": "accent", "maxw": 920, "lh": 1.15, "t": 1.0}]}

def method(name):
    return {"dur": 4.0, "items": [
        {"type": "text", "text": "That's one PSLE method:", "y": 520, "size": 56, "weight": "semibold", "maxw": 920, "t": 0.2},
        {"type": "text", "text": name, "y": 660, "size": 76, "weight": "black", "color": "accent", "maxw": 940, "lh": 1.12, "t": 0.8},
        {"type": "text", "text": "There are 27. Start in the holidays, not in March.", "y": 950, "size": 48, "color": "quiet", "maxw": 900, "lh": 1.25, "t": 1.6}]}

def end():
    c = cta("Try 3 PSLE methods free", "Worked examples · bar models · answers")
    c["items"][2]["text"] = "Free sample: link in bio"
    return c

def video(vid, question, solve, name):
    q = hook("Can your P5 child solve this?", question, 54)
    return {"id": vid, "accent": "yellow", "brand": B, "scenes": [intro(), q, solve, method(name), end()]}

v = [
    video("psle-results-01-constant-total",
          "Amy and Ben have $60 altogether. Amy gives Ben $10. Now they have the same amount. How much did Amy have at first?",
          steps(["The total stays $60", "After: $60 ÷ 2 = $30 each", "Before: $30 + $10"], "$40"),
          "Before-After: Constant Total"),
    video("psle-results-02-remainder",
          "Mei spends 1/2 of her money on a book, then 1/2 of the rest on lunch. She has $10 left. How much did she have at first?",
          {"dur": 5.5, "items": [title("Work backwards from what's left"),
              {"type": "bar", "x": 140, "y": 660, "units": 2, "u": 200, "label": "", "color": "blue", "t": 0.4},
              {"type": "bar", "x": 540, "y": 660, "units": 1, "u": 200, "color": "orange", "t": 1.0},
              {"type": "bar", "x": 740, "y": 660, "units": 1, "u": 200, "color": "yellow", "t": 1.6},
              {"type": "text", "text": "book · lunch · $10 left", "y": 860, "size": 48, "color": "quiet", "t": 1.8},
              {"type": "text", "text": "Rest = $10 + $10 = $20", "y": 1000, "size": 60, "weight": "bold", "t": 2.4},
              {"type": "text", "text": "At first = $20 × 2 = $40", "y": 1120, "size": 72, "weight": "black", "color": "accent", "t": 3.2}]},
          "Remainder Concept"),
    video("psle-results-03-constant-difference",
          "Mum is 36. Jay is 8. In how many years will Mum be 3 times as old as Jay?",
          {"dur": 5.5, "items": [title("The age gap never changes"),
              {"type": "bar", "x": 380, "y": 640, "units": 1, "u": 190, "label": "Jay", "color": "yellow", "t": 0.4},
              {"type": "bar", "x": 380, "y": 800, "units": 3, "u": 190, "label": "Mum", "color": "blue", "t": 1.0},
              {"type": "bracket", "x0": 570, "x1": 950, "y": 910, "text": "gap = 28 years", "t": 1.8}]},
          "Before-After: Constant Difference"),
]
# the remainder video needs its own answer scene too
v[1]["scenes"][2]["dur"] = 6.0
v[2]["scenes"].insert(3, steps(["2 units = 28", "1 unit = 14 (Jay's age then)", "14 − 8"], "6 years"))

for x in v:
    sc = x["scenes"]
    for s in sc[:-1]:
        for it in s["items"]:
            it["t"] = round(it.get("t", 0) * M.SLOW, 2)
        last = max(it.get("t", 0) for it in s["items"])
        s["dur"] = round(max(s["dur"] * 1.5, last + 2.8), 1)
    words = sum(len(it.get("text", "").split()) for it in sc[1]["items"])
    sc[1]["dur"] = round(max(sc[1]["dur"], words / 3.2 + 1.5), 1)
    x["scenes"] = sc[:2] + M.pause_scenes() + sc[2:]

json.dump(v, open("videos3.json", "w"), indent=1, ensure_ascii=False)
print([(x["id"], round(sum(s["dur"] for s in x["scenes"]), 1)) for x in v])
