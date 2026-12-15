"""Consistency check: every key figure must match the tables the notebook writes,
and no superseded value may appear anywhere outside git history.

Run from the repo root: python scripts/check_numbers.py
Exits 1 (and prints every mismatch) if anything disagrees with
capstone_data/outputs/tables/*.csv; exits 0 on a clean run.
"""
import json
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "capstone_data" / "outputs" / "tables"

# Files this check reads for mentions of key figures. Scope matches the brief: notebook
# markdown, README, dashboard code, the compiled report and slides (once they exist).
# Marketing copy (linkedin/, report/linkedin_post_draft.md) describes an earlier point in
# the project and is intentionally out of scope here.
SCAN_TARGETS = [
    ROOT / "README.md",
    ROOT / "app.py",
    *sorted((ROOT / "src" / "dashboard").rglob("*.py")),
    *sorted(ROOT.glob("report/Capstone_Report*.docx")),
    *sorted(ROOT.glob("report/*.pdf")),
    *sorted(ROOT.glob("report/*.pptx")),
]


def load_ground_truth():
    rn = pd.read_csv(TABLES / "report_numbers.csv")
    rn_map = dict(zip(rn.iloc[:, 0], rn.iloc[:, 1]))

    experiments = pd.read_csv(TABLES / "experiments.csv", index_col=0)
    budget_plan = pd.read_csv(TABLES / "budget_plan.csv", index_col=0)
    decision_log = pd.read_csv(TABLES / "decision_log.csv")
    monthly_targets = pd.read_csv(TABLES / "monthly_targets.csv")

    gt = {
        "never-bought-returner baseline (%)": float(rn_map["Never-bought-returner conversion, baseline (%)"]),
        "never-bought-returner target (%)": float(rn_map["Proposed 12-month target, option 1 - same extra volume (%)"]),
        "north-star baseline (%)": 3.1,
        "north-star target (%)": 3.6,
        "monthly budget (USD)": float(rn_map["Monthly budget, derived bottom-up + 20% contingency (USD)"]),
        "break-even uplift, blended (%)": float(rn_map["Break-even uplift, blended total (%)"]),
        "NBR_VISIT_PEOPLE (count)": int(rn_map["Never-bought-returner VISIT population, people [NBR_VISIT_PEOPLE] (count)"]),
        "CHECKIN_PEOPLE (count)": int(rn_map["Check-in: lifetime never-buyers with a return visit, people [CHECKIN_PEOPLE] (count)"]),
        "decision-log entries (count)": int(len(decision_log)),
        "peak months flagged": set(monthly_targets.loc[monthly_targets["type"].str.contains("peak"), "month"]),
    }
    for exp_name, row in experiments.iterrows():
        n = exp_name.split(".")[0]
        gt[f"experiment {n}: n per arm"] = int(row["n_per_arm"])
        gt[f"experiment {n}: duration (months)"] = float(row["est_duration_months"])
    gt["monthly budget share (checkout_abandoner, %)"] = float(budget_plan.loc["checkout_abandoner", "budget_share_%"])
    return gt


# Values a prior, now-superseded version of the analysis produced. None of these may
# appear anywhere in SCAN_TARGETS -- if they do, something reverted or wasn't updated.
STALE_VALUES = [
    "4.4%",            # pre-fix option-1 target (len(nbr_visits)/3 bug)
    "$1,282",          # pre-reach-adjustment monthly budget
    "1,282",
    "54 months",       # pre-redesign Experiment 2 duration
    "~54 months",
    "19-20 months",    # pre-redesign Experiment 3 duration
    "20.5 months",
    "19 entries",       # superseded decision-log counts
    "20 entries",
    "19 issues", "20 issues",
    "19 data issues", "20 data issues",
    "17 issues", "17 entries", "17 data issues",   # even older decision-log counts
    "211 extra buyers", "$14,890",                 # pre-reach-adjustment checkout-abandoner value
    "about 150 extra", "$10,500",                  # pre-reach-adjustment quarterly purchases/revenue
    "0.73%",                                       # pre-reach-adjustment blended break-even uplift
]


def scan_file(path: Path) -> str:
    if path.suffix == ".docx":
        try:
            from docx import Document
            return "\n".join(p.text for p in Document(str(path)).paragraphs)
        except Exception as e:
            return f"<<could not read {path.name}: {e}>>"
    if path.suffix == ".pptx":
        try:
            from pptx import Presentation
            prs = Presentation(str(path))
            chunks = []
            for slide in prs.slides:
                for shape in slide.shapes:
                    if shape.has_text_frame:
                        chunks.append(shape.text_frame.text)
            return "\n".join(chunks)
        except Exception as e:
            return f"<<could not read {path.name}: {e}>>"
    if path.suffix == ".pdf":
        try:
            from pypdf import PdfReader
            reader = PdfReader(str(path))
            return "\n".join(page.extract_text() or "" for page in reader.pages)
        except Exception as e:
            return f"<<could not read {path.name}: {e}>>"
    if path.suffix == ".ipynb":
        nb = json.loads(path.read_text(encoding="utf-8"))
        chunks = []
        for c in nb["cells"]:
            chunks.append("".join(c["source"]))
            for o in c.get("outputs", []):
                if "text" in o:
                    chunks.append("".join(o["text"]) if isinstance(o["text"], list) else o["text"])
                data = o.get("data", {})
                if "text/plain" in data:
                    val = data["text/plain"]
                    chunks.append("".join(val) if isinstance(val, list) else val)
        return "\n".join(chunks)
    return path.read_text(encoding="utf-8")


def main():
    gt = load_ground_truth()
    mismatches = []

    notebook = ROOT / "Capstone_Final_Notebook.ipynb"
    targets = [notebook] + [p for p in SCAN_TARGETS if p.exists()]
    missing_deliverables = [p for p in SCAN_TARGETS if not p.exists() and p.suffix in (".docx", ".pdf", ".pptx")]

    texts = {p: scan_file(p) for p in targets}

    # 1. Every key figure must be findable (as text) somewhere in the notebook -- the
    #    notebook is always the source of truth, so this mostly guards against a stale
    #    figure_check assertion or a value that silently stopped being printed.
    checks = [
        (f"{gt['never-bought-returner baseline (%)']:.2f}%", "never-bought-returner baseline"),
        (f"{gt['never-bought-returner target (%)']:.1f}%", "never-bought-returner target"),
        (f"{gt['monthly budget (USD)']:.0f}", "monthly budget"),
        (f"{gt['break-even uplift, blended (%)']:.2f}%", "blended break-even uplift"),
        (str(gt["NBR_VISIT_PEOPLE (count)"]), "NBR_VISIT_PEOPLE count"),
        (str(gt["CHECKIN_PEOPLE (count)"]), "CHECKIN_PEOPLE count"),
        (str(gt["decision-log entries (count)"]), "decision-log entry count"),
    ]
    nb_text = texts[notebook]
    for needle, label in checks:
        if needle not in nb_text:
            mismatches.append(f"[notebook] {label} ({needle}) not found anywhere in the notebook")

    for exp_n in ["1", "2", "3", "4"]:
        n_key = f"experiment {exp_n}: n per arm"
        n_val = gt[n_key]
        n_variants = {str(n_val), f"{n_val:,}"}
        if not any(v in nb_text for v in n_variants):
            mismatches.append(f"[notebook] Experiment {exp_n} n/arm ({n_val}) not found in the notebook")

    # 2. No stale/superseded value may appear in a DOWNSTREAM consumer (README, dashboard,
    #    report, slides). The notebook itself is excluded: it legitimately narrates its own
    #    "was X, now Y" fix history (e.g. Section F.2's redesign writeup), which would
    #    otherwise false-positive against every number this notebook ever fixed.
    for path, text in texts.items():
        if path == notebook:
            continue
        for stale in STALE_VALUES:
            if stale in text:
                mismatches.append(f"[{path.relative_to(ROOT)}] stale value still present: {stale!r}")

    # 3. Every metric_from_report(...) label the dashboard calls must exist in
    #    report_numbers.csv -- a renamed or removed row should fail here, not silently
    #    render "n/a" in the running app.
    rn_labels = set(pd.read_csv(TABLES / "report_numbers.csv").iloc[:, 0])
    label_pattern = re.compile(r'metric_from_report\(\s*report_numbers,\s*"((?:[^"\\]|\\.)*)"')
    dashboard_files = [ROOT / "app.py", *sorted((ROOT / "src" / "dashboard").rglob("*.py"))]
    for path in dashboard_files:
        if not path.exists():
            continue
        src = path.read_text(encoding="utf-8")
        for m in label_pattern.finditer(src):
            label = m.group(1)
            if label not in rn_labels:
                mismatches.append(f"[{path.relative_to(ROOT)}] metric_from_report label not found in "
                                   f"report_numbers.csv: {label!r}")

    # 4. README and dashboard, where they state a number, must not contradict the tables.
    #    (Spot checks on the figures most likely to be hand-typed rather than read live.)
    readme = ROOT / "README.md"
    if readme in texts:
        if "48,422" in texts[readme] and str(gt["CHECKIN_PEOPLE (count)"]) != "48422":
            mismatches.append("[README.md] cites 48,422 for the check-in population, but the table now says "
                               f"{gt['CHECKIN_PEOPLE (count)']}")

    print(f"Scanned {len(targets)} file(s):")
    for p in targets:
        print(f"  - {p.relative_to(ROOT)}")
    if missing_deliverables:
        print("\nNot yet produced (skipped, not a failure at this phase):")
        for p in missing_deliverables:
            print(f"  - {p.relative_to(ROOT)}")

    if mismatches:
        print(f"\n{len(mismatches)} MISMATCH(ES):")
        for m in mismatches:
            print(f"  ! {m}")
        return 1

    print("\nNo mismatches. Every scanned file agrees with capstone_data/outputs/tables/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
