#!/usr/bin/env python3
"""Round-robin duel kandidat desk-break-plan via sim-judge.
Usage: python3 rr-desk-break-plan.py [--provider gemini|deepseek]
Membaca kandidat dari CANDIDATES.md, duel semua pasangan finalis,
menulis hasil ke rr-results.jsonl (resume-safe: skip pasangan tercatat).
"""
import json, re, subprocess, sys, os

SLUG = "u-kiencx-seven-day-desk-break-plan-ca8b5309"
FINALISTS = ["C1", "C3", "C4", "C5", "C8", "C9"]
CAND_PATH = os.path.expanduser("~/workspace/makefun/desk-break-plan/CANDIDATES.md")
OUT = os.path.expanduser("~/workspace/makefun/desk-break-plan/rr-results.jsonl")
PROVIDER = sys.argv[sys.argv.index("--provider")+1] if "--provider" in sys.argv else "gemini"

def load():
    txt = open(CAND_PATH).read()
    parts = re.split(r"^## (C\d+|B0) .*?$", txt, flags=re.M)
    d = {}
    for i in range(1, len(parts), 2):
        lines = [l for l in parts[i+1].strip().split("\n") if l.strip()]
        d[parts[i]] = "\n".join(lines) + "\n"
    return d

def duel(a_text, b_text):
    cmd = ["python3", "sim-judge.py", "--provider", PROVIDER, "duel",
           "--slug", SLUG, "--text-a", a_text, "--text-b", b_text]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=600,
                       cwd=os.path.expanduser("~/workspace/makefun/sim-judge"))
    return r.stdout + r.stderr

def parse(out):
    res = {"raw_tail": out[-3000:]}
    calls = re.findall(r"call[12]\s+([AB])\s+\+([0-9.]+)\s+\((k\d+)\)", out)
    res["calls"] = [{"winner": w, "margin": float(m), "criterion": k} for (w, m, k) in calls]
    m = re.search(r"->\s+([AB])\s+\(avg margin ([+-]?[0-9.]+)\)", out)
    res["overall"] = {"winner": m.group(1), "avg_margin": float(m.group(2))} if m else None
    return res

def main():
    cands = load()
    missing = [f for f in FINALISTS if f not in cands]
    if missing:
        print("KANDIDAT HILANG:", missing); sys.exit(1)
    done = set()
    if os.path.exists(OUT):
        for line in open(OUT):
            try:
                j = json.loads(line)
                done.add((j["a"], j["b"], j.get("provider", "gemini")))
            except Exception:
                pass
    pairs = [(FINALISTS[i], FINALISTS[j])
             for i in range(len(FINALISTS)) for j in range(i + 1, len(FINALISTS))]
    for (a, b) in pairs:
        if (a, b, PROVIDER) in done:
            print(f"SKIP {a} vs {b} ({PROVIDER}, sudah ada)"); continue
        print(f"DUEL {a} vs {b} [{PROVIDER}] ...", flush=True)
        out = duel(cands[a], cands[b])
        parsed = parse(out)
        rec = {"a": a, "b": b, "provider": PROVIDER, "text_a": cands[a], "text_b": cands[b],
               "calls": parsed["calls"], "overall": parsed["overall"],
               "raw_tail": parsed["raw_tail"]}
        with open(OUT, "a") as f:
            f.write(json.dumps(rec) + "\n")
        print(f"  -> calls={parsed['calls']} overall={parsed['overall']}", flush=True)
    print("SELESAI. Hasil di", OUT)

if __name__ == "__main__":
    main()
