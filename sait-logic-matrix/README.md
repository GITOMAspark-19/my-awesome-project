# The SAIT Cross-Disciplinary Logic Matrix

A production-ready engineering dashboard that fuses the SAIT Civil Engineering
Technology (Construction Management Major) curriculum into one unbroken,
multi-variable feedback loop. A single natural-language command drives
structural, geotechnical, fiscal, legal, and CAD-automation outputs.

## Curriculum Integration

| Module | Courses | Function |
|---|---|---|
| NLP Gateway | COMP 261 | Parses span, load, and soil condition from raw dictation |
| Statics & Steel Design | STCS 200, SMTL 246, CIVL 351 | M_max = PL/4, required Sx, W-profile selection (Fy=345 MPa, SF=1.67) |
| Geotechnical | CIVL 226, CIVL 326 | Square footing width & depth from bearing capacity (SF=2.5) |
| Estimating & Economics | ESTM 262, ESTM 360, CIVL 356 | Steel mass takeoff, 5% waste, labour hours, total CAD cost |
| Contracts & CPM | CIVL 312, CIVL 315 | Liquidated damages: min(overrun × $1500/day, 10% of contract) |
| CAD Automation | CIVL 201 | Downloadable parametric AutoCAD `.SCR` payload |

## Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Usage

1. Type a command into the **Master Dictation Box**, e.g.
   `Optimize structural matrix over a span of 6.0m handling a concentrated load of 75kN built directly over soft_silt conditions.`
2. Set **Total Contract Value** and **Project Execution Timeline Days**.
3. Press **EXECUTE MASTER DICTATION**.
4. Terminal 1 renders the cross-disciplinary JSON matrix; Terminal 2 renders
   the raw AutoCAD `.SCR` script (downloadable).

Supported soils: `dense_gravel`, `stiff_clay`, `soft_silt`, `loose_sand`.

## Engine CLI

```bash
python3 engine.py
```
