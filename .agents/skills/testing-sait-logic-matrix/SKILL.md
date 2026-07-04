---
name: testing-sait-logic-matrix
description: Test the SAIT Cross-Disciplinary Logic Matrix Streamlit app end-to-end. Use when verifying changes to sait-logic-matrix engine or dashboard.
---

# Testing the SAIT Cross-Disciplinary Logic Matrix

## Setup
1. `pip install -r sait-logic-matrix/requirements.txt` (streamlit).
2. Run: `cd sait-logic-matrix && streamlit run app.py --server.headless true --server.port 8501`.
3. Verify with `curl -s -o /dev/null -w "%{http_code}" http://localhost:8501` → expect 200. First boot can take ~5–10s.
4. Open http://localhost:8501 in the browser; maximize the window before recording.

## Ground truth before UI testing
Always derive expected values from the engine CLI first (`python3 engine.py`, or a small
`python3 -c` snippet calling `SAITUnifiedLogicEngine.execute_master_dictation(...)`).
Then assert the UI matches exactly. This distinguishes UI-wiring bugs from engine bugs.

## Key flows to test
- Default dictation (6m span, 75kN, soft_silt, $300k, 68 days) → W310x60, 112.5 kNm,
  2.24m/0.95m footing, "High-Unstable", $12,000 LD; Terminal 2 shows .SCR with
  `RECTANG 0,0 6000.0,310` and a download button.
- NLP re-parse: soil names match with underscores OR spaces ("dense gravel" → dense_gravel).
  LD cap path: days=120, value=100000 → LD capped at $10,000, not $90,000.
- Overload (e.g. span 20m, load 500kN) → red "MATRIX FAULT: Load profile breaches material limits."

## Gotchas
- Streamlit text_area needs Ctrl+Enter or clicking outside to apply; clicking the EXECUTE
  button directly after typing works because the click blurs the field first.
- Number inputs: triple-click to select existing value before typing a replacement.
- Streamlit may show "Please wait" briefly on rerun; wait for the terminals to render
  before asserting.

## Devin Secrets Needed
None — the app is fully local with no external services.
