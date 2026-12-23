"""Generate an offline, interactive HTML dashboard from actual VoiceTrace outputs.
Run after the core notebook's analysis cells. No additional packages required.
Usage in Colab: %run /content/VoiceTrace_Dashboard.py
"""
from pathlib import Path
import base64
import csv
import html
import json

SOURCE = Path("/content/voicetrace_results")
DEST = Path("/content/VoiceTrace_Dashboard.html")

def build_dashboard(source, dest):
    source, dest = Path(source), Path(dest)
    data_file = source / "scam_results.csv"
    if not data_file.exists():
        raise FileNotFoundError("Run the VoiceTrace model and results cells first; scam_results.csv is missing.")
    with data_file.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError("No actual test results found. Upload and analyze audio first.")
    required = {"clip_id", "target_speaker", "closest_speaker", "condition", "p_fake", "rms_amplitude", "snr_db", "target_similarity", "highest_wrong_speaker_similarity", "closest_similarity", "flag"}
    if required - set(rows[0]):
        raise ValueError("Unexpected CSV columns; run the original VoiceTrace notebook.")
    embedded = json.dumps(rows, ensure_ascii=False).replace("<", "\\u003c")
    def picture(filename, title):
        path = source / filename
        if not path.is_file():
            return ""
        encoded = base64.b64encode(path.read_bytes()).decode("ascii")
        return f'<section class="panel"><h2>{html.escape(title)}</h2><img alt="{html.escape(title)}" src="data:image/png;base64,{encoded}"></section>'
    notes_path = source / "run_notes.txt"
    notes = html.escape(notes_path.read_text() if notes_path.exists() else "Run the final notebook cell to generate completeness notes.")
    template = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>VoiceTrace | Experiment results</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f7f7fa;color:#18181b;font:14px/1.5 system-ui,-apple-system,sans-serif}header{background:#fff;border-bottom:1px solid #e6e6eb} .head{max-width:1140px;margin:auto;padding:20px 24px;display:flex;gap:12px;align-items:center}.logo{width:42px;height:42px;display:grid;place-items:center;color:white;background:#7c3aed;border-radius:12px;font-size:20px;font-weight:bold}h1{margin:0;font-size:21px;letter-spacing:-.6px}.sub{color:#666675;margin:0;font-size:13px}main{max-width:1140px;margin:32px auto;padding:0 24px}h2{font-size:17px;margin:0 0 16px;letter-spacing:-.25px}.notice{padding:12px 16px;background:#f1ebff;border-radius:10px;color:#563499;margin:0 0 24px}.panel{background:white;border:1px solid #e7e7ef;border-radius:14px;padding:22px;margin-bottom:20px}.controls{display:flex;gap:12px;align-items:end;flex-wrap:wrap;margin-bottom:20px}label{display:flex;flex-direction:column;gap:5px;color:#555;flex:1;min-width:160px}select,button{font:inherit;padding:10px 12px;border:1px solid #dcdce5;border-radius:8px;background:white;color:#18181b}button{cursor:pointer}select:focus,button:focus{outline:2px solid #7c3aed;outline-offset:2px}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}.metric{border:1px solid #ececf1;border-radius:10px;padding:14px}.metric span{color:#73737f;font-size:12px}.metric strong{display:block;font-size:24px;letter-spacing:-.7px;overflow-wrap:anywhere}.status{padding:8px 12px;border-radius:8px;display:inline-block;margin:18px 0 4px;background:#f0edff;color:#5b21b6}.status.suspect{background:#fff1e5;color:#9a3412}.bar{height:8px;border-radius:10px;background:#ebe8f4;margin-top:10px;overflow:hidden}.fill{background:#7c3aed;height:100%;border-radius:10px}img{width:100%;height:auto;display:block}.scroll{overflow:auto}table{border-collapse:collapse;width:100%;font-size:13px;white-space:nowrap}th,td{text-align:left;padding:11px 10px;border-bottom:1px solid #eee}th{color:#6b6b77;font-weight:600}tbody tr:hover{background:#f7f5ff}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f7f7fa;padding:15px;border-radius:10px;font:inherit;color:#555}footer{color:#71717a;text-align:center;margin:24px;font-size:12px}@media(max-width:580px){main{padding:0 12px;margin-top:18px}.panel{padding:14px}.head{padding:16px}.metric strong{font-size:20px}}@media print{body{background:white}.panel{break-inside:avoid}button,.controls{display:none}}
</style></head><body>
<header><div class="head"><div class="logo" aria-hidden="true">V</div><div><h1>VoiceTrace</h1><p class="sub">Acoustic deepfake detection · CS-999 project</p></div></div></header>
<main><div class="notice">Experimental results only. Synthetic speech scores and similarities are not proof of identity or fraud.</div>
<section class="panel"><h2>Analyze recorded clips</h2><div class="controls"><label>Target speaker<select id="speaker"></select></label><label>Recording condition<select id="condition"></select></label><label>Test recording<select id="clip"></select></label><button id="reset" type="button">Reset filters</button></div>
<div class="cards"><div class="metric"><span>Closest reference</span><strong id="closest">—</strong></div><div class="metric"><span>Deepfake score</span><strong id="fake">—</strong><div class="bar"><div class="fill" id="fakebar"></div></div></div><div class="metric"><span>Target cosine similarity</span><strong id="sim">—</strong></div><div class="metric"><span>Highest wrong-speaker similarity</span><strong id="wrong">—</strong></div><div class="metric"><span>RMS amplitude</span><strong id="rms">—</strong></div><div class="metric"><span>Estimated SNR</span><strong id="snr">—</strong></div></div><div class="status" id="status">—</div><p class="sub">A score threshold of 0.50 is used for the demo classification.</p></section>
<section class="panel"><h2>Test results <span class="sub" id="count"></span></h2><div class="scroll"><table><thead><tr><th>Recording</th><th>Target</th><th>Closest</th><th>Target similarity</th><th>P(fake)</th><th>RMS</th><th>SNR (dB)</th></tr></thead><tbody id="table"></tbody></table></div></section>
@@PICTURES@@
<section class="panel"><h2>Run notes and limitations</h2><pre>@@NOTES@@</pre></section>
</main><footer>Ahsan Kamran · Jawad Ali · Hassan Mustufa</footer>
<script type="application/json" id="results">@@DATA@@</script>
<script>
"use strict";
const data=JSON.parse(document.getElementById("results").textContent);
const $=id=>document.getElementById(id);
const number=v=>v===undefined||v===null||String(v).trim()===""?NaN:Number(v);
const fmt=(v,n=3)=>Number.isFinite(number(v))?number(v).toFixed(n):"N/A";
const pct=v=>Number.isFinite(number(v))?(number(v)*100).toFixed(1)+"%":"N/A";
function options(el,values,all){el.replaceChildren();if(all){el.add(new Option("All",""));}for(const item of [...new Set(values)])el.add(new Option(item,item));}
options($("speaker"),data.map(r=>r.target_speaker),true);
options($("condition"),data.map(r=>r.condition),true);
function selected(){return data.filter(r=>(!$("speaker").value||r.target_speaker===$("speaker").value)&&(!$("condition").value||r.condition===$("condition").value));}
function fill(){
 const rows=selected();options($("clip"),rows.map(r=>r.clip_id),false);$("count").textContent="("+rows.length+" of "+data.length+")";
 $("table").replaceChildren();
 for(const r of rows){const tr=document.createElement("tr");for(const v of [r.clip_id,r.target_speaker,r.closest_speaker,fmt(r.target_similarity),pct(r.p_fake),fmt(r.rms_amplitude,4),fmt(r.snr_db,1)]){const td=document.createElement("td");td.textContent=v;tr.append(td);} tr.addEventListener("click",()=>{$("clip").value=r.clip_id;render();});$("table").append(tr);}
 render();
}
function render(){const r=data.find(x=>x.clip_id===$("clip").value);$("closest").textContent=r?r.closest_speaker:"—";$("fake").textContent=r?pct(r.p_fake):"—";$("sim").textContent=r?fmt(r.target_similarity):"—";$("wrong").textContent=r?fmt(r.highest_wrong_speaker_similarity):"—";$("rms").textContent=r?fmt(r.rms_amplitude,4):"—";$("snr").textContent=r?fmt(r.snr_db,1):"—";$("fakebar").style.width=(r&&Number.isFinite(number(r.p_fake))?Math.max(0,Math.min(100,100*number(r.p_fake))):0)+"%";$("status").textContent=!r?"No matching recordings":r.flag==="SCAM_CLONE"?"Suspected synthetic speech (model flag)":"Below synthetic-score threshold";$("status").classList.toggle("suspect",!!r&&r.flag==="SCAM_CLONE");}
$("speaker").addEventListener("change",fill);$("condition").addEventListener("change",fill);$("clip").addEventListener("change",render);$("reset").addEventListener("click",()=>{$("speaker").value="";$("condition").value="";fill();});fill();
</script></body></html>'''
    pics = picture("condition_comparison.png", "Comparison by recording condition") + picture("similarity_graph.png", "BFS voice similarity graph")
    # Substitute one occurrence per token; data are embedded last.
    page = template.replace("@@PICTURES@@", pics).replace("@@NOTES@@", notes).replace("@@DATA@@", embedded)
    dest.write_text(page, encoding="utf-8")
    return dest

if __name__ == "__main__":
    out = build_dashboard(SOURCE, DEST)
    print("Dashboard generated:", out)
    try:
        from google.colab import files
        files.download(str(out))
    except ImportError:
        pass
