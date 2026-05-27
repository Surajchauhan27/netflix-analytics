"""
Netflix Data Analysis — Master Runner Script
============================================
Run this single script to execute the complete analysis pipeline:
  1. Data Cleaning
  2. EDA Visualisations (12 charts)
  3. Statistical Analysis & Reports

Usage:
    python run_all.py
"""

import io
import os
import sys
import time
import subprocess

# Force UTF-8 output on Windows so emoji in subprocess prints correctly
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

# ── Resolve project root (directory containing this script) ──────────────────
ROOT = os.path.dirname(os.path.abspath(__file__))

PIPELINE = [
    ("📥 Step 1/3  Data Cleaning",         os.path.join(ROOT, "notebooks", "01_data_cleaning.py")),
    ("📊 Step 2/3  EDA Visualisations",    os.path.join(ROOT, "notebooks", "02_eda_visualizations.py")),
    ("📈 Step 3/3  Statistical Analysis",  os.path.join(ROOT, "notebooks", "03_statistical_analysis.py")),
]

SEP = "=" * 65


def run_step(label: str, script: str) -> bool:
    print(f"\n{SEP}")
    print(f"  {label}")
    print(SEP)
    start = time.time()
    result = subprocess.run(
        [sys.executable, script],
        cwd=ROOT,          # always run from project root
        capture_output=False,
    )
    elapsed = time.time() - start
    if result.returncode == 0:
        print(f"\n  ✅  Completed in {elapsed:.1f}s")
        return True
    else:
        print(f"\n  ❌  FAILED  (exit code {result.returncode})")
        return False


def main():
    print(f"\n{'🎬 NETFLIX DATA ANALYSIS — FULL PIPELINE':^65}")
    print(SEP)
    print(f"  Project root : {ROOT}")
    print(f"  Python       : {sys.version.split()[0]}")
    print(SEP)

    # Ensure output directories exist
    for d in ("screenshots", "reports"):
        os.makedirs(os.path.join(ROOT, d), exist_ok=True)

    total_start = time.time()
    success_count = 0

    for label, script in PIPELINE:
        if not os.path.exists(script):
            print(f"\n  ⚠️  Script not found: {script}")
            continue
        if run_step(label, script):
            success_count += 1

    total = time.time() - total_start
    print(f"\n{SEP}")
    print(f"  Pipeline complete: {success_count}/{len(PIPELINE)} steps passed")
    print(f"  Total time: {total:.1f}s")
    print(f"\n  📁 Charts saved  → screenshots/")
    print(f"  📁 Reports saved → reports/")
    print(SEP)
    print()


if __name__ == "__main__":
    main()
