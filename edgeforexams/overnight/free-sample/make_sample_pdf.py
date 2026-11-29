"""Builds the free 'CMFAS Starter Sample' PDF (lead magnet) from the site's own data.
Run from the repo root:  python3 edgeforexams/overnight/free-sample/make_sample_pdf.py
Needs Playwright + Chrome (NODE_PATH=$(npm root -g)) and the @fontsource files in /tmp/fonts.
Content is 100% original and also free on the website, so it is safe in this public repo."""
import html, os, subprocess, sys
sys.path.insert(0, os.getcwd())
from extras_data import SAMPLE_QUIZ
E = html.escape
F = "/tmp/fonts/node_modules/@fontsource"
here = os.path.dirname(os.path.abspath(__file__))
L = "ABCD"
qs = SAMPLE_QUIZ["questions"]
qhtml = "".join(f'<div class="q"><span class="tag">{E(t)}</span><p><b>Q{n}.</b> {E(stem)}</p><ol type="A">' + "".join(f"<li>{E(o)}</li>" for o in opts) + "</ol></div>"
                for n, (t, ep, stem, opts, ok, ex) in enumerate(qs, 1))
ahtml = "".join(f'<div class="a"><p><b>Q{n}: {L[ok]}. {E(opts[ok])}</b></p><p>{E(ex)}</p></div>' for n, (t, ep, stem, opts, ok, ex) in enumerate(qs, 1))
doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Inter;src:url(file://{F}/inter/files/inter-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:Inter;src:url(file://{F}/inter/files/inter-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:Inter;src:url(file://{F}/inter/files/inter-latin-800-normal.woff2);font-weight:800}}
@font-face{{font-family:Serif;src:url(file://{F}/source-serif-4/files/source-serif-4-latin-700-normal.woff2);font-weight:700}}
@page{{size:A4;margin:18mm 16mm}} @page :first{{margin:0}}
body{{font-family:Inter;color:#13233f;font-size:10.5pt;line-height:1.5;margin:0}}
h1,h2{{font-family:Serif;font-weight:700;line-height:1.15}} h2{{font-size:17pt;margin:0 0 8px;border-bottom:2px solid #1b3a8a;padding-bottom:4px}}
.cover{{height:296mm;background:#13233f;color:#fff;padding:22mm 18mm;box-sizing:border-box;display:flex;flex-direction:column;page-break-after:always;margin:0;width:210mm}}
.cover h1{{font-size:34pt;margin:30mm 0 10px}} .cover .k{{letter-spacing:.14em;font-size:9pt;font-weight:600;color:#c9d3ea}}
.cover p{{font-size:13pt;color:#dfe5f2;max-width:140mm}} .cover .foot{{margin-top:auto;font-size:9pt;color:#c9d3ea}}
.bars span{{display:block;height:9px;background:#fff;margin:5px 0}} .bars span:nth-child(1){{width:46px}} .bars span:nth-child(2){{width:34px;background:#7d97d6}} .bars span:nth-child(3){{width:46px}}
table{{border-collapse:collapse;width:100%;margin:8px 0 14px;font-size:9.5pt}} th,td{{border:1px solid #d8d1c2;padding:5px 7px;text-align:left;vertical-align:top}} th{{background:#efeadf}}
.page{{page-break-after:always}} .q,.a{{break-inside:avoid;margin:0 0 10px;padding:8px 10px;border:1px solid #d8d1c2;border-radius:5px}}
.q ol{{margin:4px 0 0 18px;padding:0}} .q p,.a p{{margin:2px 0}} .tag{{font-size:7.5pt;font-weight:800;letter-spacing:.06em;color:#1b3a8a}}
.box{{background:#f6f3ec;border-left:4px solid #1b3a8a;padding:8px 12px;margin:10px 0}} .note{{font-size:8.5pt;color:#5a6478}}
a{{color:#1b3a8a}}
</style></head><body>
<section class="cover"><div class="bars"><span></span><span></span><span></span></div><div class="k" style="margin-top:6px">EDGE 4 EXAMS · FREE SAMPLE</div>
<h1>CMFAS Starter Sample</h1><p>Which papers you need, 10 original questions across seven papers with full working, and the five ILP formulas for M9 on one page.</p>
<div class="foot">edge4exams.com · Independent study aid. Not affiliated with SCI, IBF, MAS or GIA. Every question is original, not a real exam question. Updated November 2026.</div></section>
<section class="page"><h2>1. Which papers do you need?</h2>
<table><tr><th>If you will advise on…</th><th>You need</th><th>Combined paper</th></tr>
<tr><td>Life insurance, incl. ILPs</td><td>RES5 + M9 + M9A</td><td>CM-LIP</td></tr>
<tr><td>Unit trusts (CIS)</td><td>RES5 + M8 + M8A</td><td>CM-CIS</td></tr>
<tr><td>Life insurance and unit trusts</td><td>RES5 + M8 + M8A + M9 + M9A</td><td>CM-LIC</td></tr>
<tr><td>Health insurance</td><td>Add HI</td><td>–</td></tr>
<tr><td>Securities, at a financial adviser</td><td>RES5 + CM-EIP</td><td>–</td></tr>
<tr><td>General insurance, personal / commercial / both</td><td>BCP + PGI / BCP + ComGI / all three</td><td>CGI</td></tr></table>
<p class="note">Source: MAS Notice FAA-N26 (in force 1 April 2024) and the GIA Agents' Registration Regulations. Your firm's compliance team confirms the exact set for your appointment.</p>
<h2 style="margin-top:16px">2. The papers at a glance</h2>
<table><tr><th>Paper</th><th>Questions</th><th>Time</th><th>Pass mark</th></tr>
<tr><td>RES5</td><td>150</td><td>3 hours</td><td>75% Part I and 80% Part II, same sitting</td></tr>
<tr><td>M9</td><td>100</td><td>2 hours</td><td>70%</td></tr><tr><td>M9A</td><td>50</td><td>1 hour</td><td>70%</td></tr>
<tr><td>M8 / M8A</td><td>50 each</td><td>About 1 hour each</td><td>70%</td></tr><tr><td>HI</td><td>50</td><td>75 minutes</td><td>70%</td></tr>
<tr><td>BCP</td><td>40</td><td>45 minutes</td><td>70%</td></tr><tr><td>PGI / ComGI</td><td>50 each</td><td>75 minutes each</td><td>70%</td></tr></table>
<p class="note">Formats change. Check the current details with SCI before you book.</p>
<h2 style="margin-top:16px">3. The five M9 ILP formulas</h2>
<div class="box"><b>Invested</b> = premium × allocation rate<br><b>Units bought</b> = amount invested ÷ <u>offer</u> price<br><b>Spread %</b> = (offer − bid) ÷ offer<br>
<b>Units cancelled for a charge</b> = charge ÷ <u>bid</u> price<br><b>Death benefit</b>: "higher of" sum assured or account value, or sum assured "plus" account value: read which.</div>
<p>Worked through with numbers: <a href="https://edge4exams.com/cmfas-m9-ilp-calculations/">edge4exams.com/cmfas-m9-ilp-calculations</a></p></section>
<section class="page"><h2>4. Ten questions (answers on the next page)</h2><p class="note">Give yourself about 10 minutes. Most papers need 70%, so aim for 7.</p>{qhtml}</section>
<section class="page"><h2>5. Answers and working</h2>{ahtml}</section>
<section><h2>6. What to do next</h2>
<p>Look at which paper's questions you got wrong: that's the one to start with. Each paper has a free page of 8 more original questions with answers:</p>
<ul><li>RES5: edge4exams.com/cmfas-res5-practice-questions</li><li>M9: edge4exams.com/cmfas-m9-practice-questions</li><li>M9A: edge4exams.com/cmfas-m9a-practice-questions</li>
<li>M8: edge4exams.com/cmfas-m8-practice-questions</li><li>HI: edge4exams.com/cmfas-hi-practice-questions</li><li>BCP: edge4exams.com/sci-bcp-practice-questions</li></ul>
<p>When you're ready for a full-length mock, each pack has shortcut notes, a trap list and an original mock with every answer explained: <a href="https://edge4exams.com">edge4exams.com</a>.</p>
<p class="note" style="margin-top:20px">Edge 4 Exams Singapore · info@edge4exams.com · Independent study aid, not affiliated with SCI, IBF, MAS or GIA. Every question is original. Exam rules change; always check SCI/IBF.</p></section>
</body></html>"""
open("/tmp/sample.html", "w").write(doc)
out = os.path.join(here, "cmfas-starter-sample.pdf")
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch({{executablePath:'/usr/bin/google-chrome'}});const p=await b.newPage();
await p.goto('file:///tmp/sample.html');await p.waitForTimeout(500);await p.pdf({{path:'{out}',format:'A4',printBackground:true,preferCSSPageSize:true}});await b.close();}})();"""
open("/tmp/mkpdf.js", "w").write(js)
subprocess.run(["node", "/tmp/mkpdf.js"], check=True, env={**os.environ, "NODE_PATH": subprocess.check_output(["npm", "root", "-g"], text=True).strip()})
print("wrote", out)
