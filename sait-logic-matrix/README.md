# The SAIT Ultra-Instinctual Cross-Disciplinary Knowledge Core & Parametric CAD Suite

A production-ready engineering dashboard fusing 24 SAIT Civil Engineering
Technology curriculum modules into one unbroken multi-variable feedback loop.
A single natural-language command drives structural, geotechnical, hydraulic,
fiscal, scheduling, legal, safety, surveying, and CAD-automation outputs.

## 24-Course Knowledge Core

| Core | Courses | Function |
|---|---|---|
| Statics & Structures | STCS 200, SMTL 246, CIVL 351, CIVL 353, CIVL 354 | Reactions/SFD/BMD, Sx & deflection checks, CISC W-shape selection, rebar area/spacing/ld, timber alternative |
| Geotechnical & Hydraulics | CIVL 226, CIVL 326, CIVL 242, CIVL 342 | USCS classification, effective stress, Terzaghi-style footing sizing, Rankine lateral pressure, Manning pipe capacity, rational-method runoff |
| Quantity & Finance | ESTM 262, ESTM 360, CIVL 356 | Steel/concrete/rebar/excavation takeoff, costed bid with 15% OH&P, PV of LD exposure, ROI |
| Project Management | CIVL 201, CIVL 315, CIVL 316 | WBS phases, CPM duration & float, crane radius & staging |
| Legal & Safety | CIVL 312, CIVL 212, CIVL 112 | CCDC liquidated damages with 10% cap, ethics review triggers, hazard flags |
| Surveying & Graphics | SURV 200, SURV 300, CIVL 101 | Closed traverse, UTM mapping, BIM grid spacing |
| Applied Sciences & Data | MATH 238, CIVL 115, COMP 261 | Governing equations, concrete mix design (w/c 0.45), NLP parsing |

## Universal Parametric CAD Pipeline

Terminal 2 generates a multi-layered AutoCAD `.SCR` payload with standard
layers (Structural_Steel C3, Foundation_Concrete C4, Reinforcement_Rebar C1,
Annotations_Dimensions C7), XLINE axis grids, PLINE beam profile, footings
with excavation boundaries, 15M rebar mat, and DIMLINEAR annotations —
downloadable and runnable in AutoCAD via the `SCRIPT` command.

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
