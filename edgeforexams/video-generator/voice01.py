"""Video 01 with voiceover, otter mascot and an end bell.
Scene lengths are fitted to the voice clips. Usage: python3 voice01.py"""
import json, subprocess, os, glob

UP = "/mnt/user-data/uploads"
def clip(tag):  # newest upload wins, so re-recorded lines replace old ones
    return max(glob.glob(f"{UP}/*-{tag}.mp3"), key=os.path.getmtime)
def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))

v = [x for x in json.load(open("videos3.json")) if x["id"] == "psle-results-01-constant-total"][0]
v = json.loads(json.dumps(v)); v["id"] = "psle-results-01-voice"
sc = v["scenes"]          # 0 intro, 1 question, 2-4 pause (replaced), 5 solve, 6 method, 7 cta
LEAD = 0.35

# one steady 3-second pause scene: the number changes in place, nothing blinks
pause = {"dur": 3.0, "items": [
    {"type": "panel", "x": 430, "y": 430, "w": 80, "h": 240, "r": 20, "color": "accent", "t": 0, "ramp": 0},
    {"type": "panel", "x": 570, "y": 430, "w": 80, "h": 240, "r": 20, "color": "accent", "t": 0, "ramp": 0},
    {"type": "text", "text": "PAUSE", "y": 740, "size": 120, "weight": "black", "t": 0, "ramp": 0},
    {"type": "text", "text": "Try it yourself first", "y": 900, "size": 56, "color": "quiet", "t": 0, "ramp": 0},
    {"type": "image", "src": "otter-point-l.png", "x": 120, "y": 1240, "w": 380, "t": 0, "ramp": 0}] + [
    {"type": "text", "text": n, "y": 1060, "size": 160, "weight": "black", "color": "accent", "t": k, "until": k + 1, "ramp": 0}
    for k, n in enumerate(["3", "2", "1"])]}

L = lambda txt, y, t, **k: dict({"type": "text", "text": txt, "x": 110, "y": y, "size": 46, "weight": "bold", "align": "left", "t": t}, **k)
seg = lambda w, c, txt: {"w": w, "color": c, "text": txt}
solve = {"dur": 0, "items": [
    {"type": "text", "text": "Draw the AFTER model first", "y": 380, "size": 62, "weight": "bold", "maxw": 940, "t": 0.2},
    {"type": "text", "text": "The total stays $60", "y": 480, "size": 48, "color": "quiet", "t": 0.5},
    L("AFTER", 580, 2.2, color="accent", size=40),
    L("Amy", 655, 2.4), {"type": "stack", "x": 300, "y": 630, "h": 100, "segments": [seg(360, "blue", "$30")], "t": 2.4},
    L("Ben", 785, 2.9), {"type": "stack", "x": 300, "y": 760, "h": 100, "segments": [seg(360, "yellow", "$30")], "t": 2.9},
    {"type": "text", "text": "same amount", "x": 700, "y": 735, "size": 40, "color": "quiet", "align": "left", "t": 3.6},
    L("BEFORE", 930, 5.6, color="accent", size=40),
    L("Amy", 1005, 5.8), {"type": "stack", "x": 300, "y": 980, "h": 100, "segments": [seg(360, "blue", "$30"), seg(150, "orange", "+$10")], "t": 5.8},
    {"type": "text", "text": "the $10 she gave", "x": 640, "y": 1110, "size": 36, "color": "quiet", "align": "left", "t": 6.8},
    {"type": "text", "text": "Amy at first = $40", "y": 1230, "size": 92, "weight": "black", "color": "accent", "maxw": 960, "t": 8.4}]}

sc = sc[:2] + [pause] + sc[5:]
# new ending: honest about difficulty, sells "which method to use"
for it in sc[4]["items"]:
    if it.get("text", "").startswith("There are 27"):
        it["text"] = "Simple on purpose. Real PSLE questions are harder, but the method is the same."
        it["t"] = 2.6; it["size"] = 50; it["lh"] = 1.3
sc[5] = {"dur": 4.0, "fade_out": False, "items": [
    {"type": "text", "text": "Know which method to use, every time", "y": 520, "size": 76, "weight": "black", "maxw": 940, "lh": 1.1, "t": 0},
    {"type": "text", "text": "27 methods · clue words to spot each one · worked examples", "y": 790, "size": 44, "color": "quiet", "maxw": 900, "lh": 1.3, "t": 1.2},
    {"type": "pill", "text": "Free sample: link in bio", "y": 1000, "size": 44, "t": 6.2},
    {"type": "text", "text": "Edge 4 Exams SG", "y": 1200, "size": 38, "color": "quiet", "t": 6.6}]}   # 0 intro, 1 question, 2 pause, 3 solve, 4 method, 5 cta
sc[3] = solve
v["scenes"] = sc
plan = {0: "01-a", 1: "01-b", 2: "01-c", 3: "01-d", 4: "01-e", 5: "01-f"}
pad = {0: 0.6, 1: 1.4, 3: 1.6, 4: 0.8, 5: 2.0}
for i, tag in plan.items():
    d = dur(clip(tag))
    if i in pad:
        sc[i]["dur"] = round(max(sc[i]["dur"], LEAD + d + pad[i]), 2)

def otter(pose, x=640, y=1360, w=380, t=0.4):
    return {"type": "image", "src": f"otter-{pose}.png", "x": x, "y": y, "w": w, "t": t}
sc[0]["items"].append(otter("wave", t=0.2))
sc[1]["items"].append(otter("think", x=660, y=1400, w=340, t=0.6))
sc[3]["items"].append(otter("point-l", x=60, y=1420, w=280, t=8.6))
sc[4]["items"].append(otter("cheer", x=330, y=1180, w=420, t=0.2))
sc[5]["items"].append(otter("wave", x=330, y=1330, w=420, t=0.2))

json.dump([v], open("videos-voice01.json", "w"), indent=1, ensure_ascii=False)
starts, t = [], 0.0
for s in sc:
    starts.append(t); t += s["dur"]
total = t
print("total", round(total, 2), [s["dur"] for s in sc])

import sys
if "--check" in sys.argv:
    import render
    for i, s in enumerate(sc):
        render.still(v, i, s["dur"] - 0.3, f"/tmp/vc_{i}.png")
    sys.exit()
subprocess.run(["python3", "render.py", "videos-voice01.json", "out-voice"], check=True)

# bell: two struck partials with a quick decay, synthesised (no stock sound needed)
bell_at = starts[5] + LEAD + dur(clip("01-f")) + 0.25
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
    "aevalsrc='0.55*sin(2*PI*1318.5*t)*exp(-3.2*t)+0.3*sin(2*PI*2637*t)*exp(-4.5*t)+0.12*sin(2*PI*3955*t)*exp(-6*t)':s=44100:d=1.8",
    "-ac", "2", "bell.wav"], check=True)

inputs, filt, labels = [], [], []
for n, (i, tag) in enumerate(plan.items()):
    inputs += ["-i", clip(tag)]
    ms = int((starts[i] + (0.1 if i == 2 else LEAD)) * 1000)
    filt.append(f"[{n+1}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{n}]"); labels.append(f"[a{n}]")
nb = len(plan) + 1
inputs += ["-i", "bell.wav"]
ms = int(bell_at * 1000)
filt.append(f"[{nb}:a]volume=0.6,adelay={ms}|{ms}[bell]"); labels.append("[bell]")
filt.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest,apad,atrim=0:{total:.2f}[mix]")
src = "out-voice/psle-results-01-voice.mp4"
final = "out-voice/psle-results-01-voice-final.tmp.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src] + inputs +
               ["-filter_complex", ";".join(filt), "-map", "0:v", "-map", "[mix]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", final], check=True)
os.replace(final, "out-voice/psle-results-01-with-voice.mp4")
print("done", bell_at)
