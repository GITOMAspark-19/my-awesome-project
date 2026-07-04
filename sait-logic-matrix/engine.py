"""The SAIT Ultra-Instinctual Cross-Disciplinary Knowledge Core.

24 interconnected algorithmic modules spanning the SAIT Civil Engineering
Technology curriculum, executed as one unbroken multi-variable feedback loop
from a single natural-language master dictation.

Cores:
  Statics & Structures     — STCS 200, SMTL 246, CIVL 351, CIVL 353, CIVL 354
  Geotechnical & Hydraulics — CIVL 226, CIVL 326, CIVL 242, CIVL 342
  Quantity Surveying        — ESTM 262, ESTM 360, CIVL 356
  Project Management        — CIVL 201, CIVL 315, CIVL 316
  Legal, Contracts & Safety — CIVL 312, CIVL 212, CIVL 112
  Surveying & Graphics      — SURV 200, SURV 300, CIVL 101
  Applied Sciences & Data   — MATH 238, CIVL 115, COMP 261
"""

import re
import math
import json


class SAITUnifiedLogicEngine:
    def __init__(self, steel_cost_per_kg=2.80, labor_rate_per_hr=45.00, baseline_days=60, penalty_per_day=1500, contract_cap=0.10,
                 concrete_cost_per_m3=250.0, rebar_cost_per_kg=1.95, discount_rate=0.06):
        # ESTM 262 / ESTM 360 / CIVL 312 / CIVL 356: fiscal & legal baselines
        self.steel_cost_per_kg = steel_cost_per_kg
        self.labor_rate_per_hr = labor_rate_per_hr
        self.baseline_days = baseline_days
        self.penalty_per_day = penalty_per_day
        self.contract_cap = contract_cap
        self.concrete_cost_per_m3 = concrete_cost_per_m3
        self.rebar_cost_per_kg = rebar_cost_per_kg
        self.discount_rate = discount_rate

        # SMTL 246 / CIVL 351: CISC W-shape registry (Sx cm³, Ix 10^6 mm⁴, depth mm)
        self.steel_profiles = [
            {"designation": "W150x22", "mass_kg_m": 22.0, "Sx_cm3": 174.0,  "Ix_1e6mm4": 12.1,  "depth_mm": 150},
            {"designation": "W200x36", "mass_kg_m": 35.9, "Sx_cm3": 342.0,  "Ix_1e6mm4": 34.4,  "depth_mm": 200},
            {"designation": "W250x45", "mass_kg_m": 44.8, "Sx_cm3": 535.0,  "Ix_1e6mm4": 71.1,  "depth_mm": 250},
            {"designation": "W310x60", "mass_kg_m": 59.7, "Sx_cm3": 844.0,  "Ix_1e6mm4": 129.0, "depth_mm": 310},
            {"designation": "W360x79", "mass_kg_m": 78.7, "Sx_cm3": 1280.0, "Ix_1e6mm4": 227.0, "depth_mm": 360}
        ]

        # CIVL 226 / CIVL 326: geotechnical registry (Terzaghi-style parameters)
        self.soil_registry = {
            "dense_gravel": {"bearing_capacity_kPa": 400, "excavation_factor": 1.0, "risk": "Low",
                             "uscs": "GW", "unit_weight_kNm3": 21.0, "friction_angle_deg": 38, "runoff_coeff": 0.35},
            "stiff_clay":   {"bearing_capacity_kPa": 150, "excavation_factor": 1.4, "risk": "Medium",
                             "uscs": "CL", "unit_weight_kNm3": 19.0, "friction_angle_deg": 24, "runoff_coeff": 0.55},
            "soft_silt":    {"bearing_capacity_kPa": 75,  "excavation_factor": 1.9, "risk": "High-Unstable",
                             "uscs": "ML", "unit_weight_kNm3": 17.5, "friction_angle_deg": 28, "runoff_coeff": 0.65},
            "loose_sand":   {"bearing_capacity_kPa": 100, "excavation_factor": 1.2, "risk": "Medium-Sifting",
                             "uscs": "SP", "unit_weight_kNm3": 18.0, "friction_angle_deg": 30, "runoff_coeff": 0.45}
        }

    # ------------------------------------------------------------------
    # Module 24 — COMP 261: Data Automation & NLP Systems
    # ------------------------------------------------------------------
    def parse_dictation(self, prompt: str):
        span_match = re.search(r'(?:span of\s*|span\s*[:=]?\s*)(\d+(?:\.\d+)?)', prompt, re.IGNORECASE)
        load_match = re.search(r'(?:load of\s*|load\s*[:=]?\s*)(\d+(?:\.\d+)?)', prompt, re.IGNORECASE)

        detected_soil = "stiff_clay"
        for soil in self.soil_registry:
            if soil in prompt.lower() or soil.replace("_", " ") in prompt.lower():
                detected_soil = soil
                break

        span = float(span_match.group(1)) if span_match else 5.0
        load = float(load_match.group(1)) if load_match else 50.0
        return span, load, detected_soil

    # ------------------------------------------------------------------
    # Master execution loop — every module feeds the next
    # ------------------------------------------------------------------
    def execute_master_dictation(self, prompt: str, project_value: float, actual_days: int):
        span, load, soil_key = self.parse_dictation(prompt)
        soil = self.soil_registry[soil_key]

        # ============ STATICS & STRUCTURES CORE ============

        # 1. STCS 200: Equilibrium — simply supported beam, central point load P
        #    R_A = R_B = P/2 ; V_max = P/2 ; M_max = P*L/4
        reaction_kN = load / 2.0
        shear_max_kN = load / 2.0
        max_moment_kNm = (load * span) / 4.0

        # 2. SMTL 246: sigma_allow = Fy/1.67 ; Sx_req = M/sigma ; delta = P*L^3/(48*E*I)
        allowable_stress_Pa = (345 * 1e6) / 1.67
        required_Sx_cm3 = ((max_moment_kNm * 1000.0) / allowable_stress_Pa) * 1e6

        # 3. CIVL 351: CISC registry lookup — lightest W-shape with Sx >= Sx_req
        selected_profile = None
        for profile in self.steel_profiles:
            if profile["Sx_cm3"] >= required_Sx_cm3:
                selected_profile = profile
                break
        if not selected_profile:
            raise ValueError("Load profile breaches material limits.")

        E_Pa = 200e9
        Ix_m4 = selected_profile["Ix_1e6mm4"] * 1e6 * 1e-12
        deflection_mm = ((load * 1000.0) * (span ** 3) / (48.0 * E_Pa * Ix_m4)) * 1000.0
        deflection_limit_mm = span * 1000.0 / 360.0
        flexural_stress_MPa = (max_moment_kNm * 1e6) / (selected_profile["Sx_cm3"] * 1e3)  # N·mm / mm³

        # ============ GEOTECHNICAL & HYDRAULICS CORE ============

        # 6. CIVL 226: effective stress at footing depth sigma' = gamma * z
        axial_footing_load = load * 2.0
        # 7. CIVL 326: A_req = (P*SF)/q_allow ; B = sqrt(A) (square footing)
        required_area_m2 = (axial_footing_load * 2.5) / soil["bearing_capacity_kPa"]
        footing_width_m = math.sqrt(required_area_m2)
        footing_depth_m = 0.5 * soil["excavation_factor"]
        effective_stress_kPa = soil["unit_weight_kNm3"] * footing_depth_m
        # Rankine active pressure coefficient Ka = tan²(45 − φ/2)
        ka = math.tan(math.radians(45.0 - soil["friction_angle_deg"] / 2.0)) ** 2
        lateral_pressure_kPa = ka * soil["unit_weight_kNm3"] * footing_depth_m

        # 8. CIVL 242: site drainage pipe via Manning Q = (1/n)*A*R^(2/3)*S^(1/2)
        catchment_area_m2 = (span + 6.0) * (footing_width_m * 2 + 6.0)
        design_rainfall_m_hr = 0.05  # 50 mm/hr design storm
        # 9. CIVL 342: Rational method Q = C*i*A
        runoff_m3_hr = soil["runoff_coeff"] * design_rainfall_m_hr * catchment_area_m2
        pipe_n, pipe_slope, pipe_d = 0.013, 0.01, 0.3
        pipe_area = math.pi * pipe_d ** 2 / 4.0
        pipe_R = pipe_d / 4.0
        pipe_capacity_m3_hr = (1.0 / pipe_n) * pipe_area * pipe_R ** (2.0 / 3.0) * math.sqrt(pipe_slope) * 3600.0

        # ============ REINFORCED CONCRETE & TIMBER ============

        # 4. CIVL 353: footing flexure — As = Mf/(0.9*fy*0.9*d), 15M bars @ computed spacing
        d_eff_mm = footing_depth_m * 1000.0 - 75.0  # 75mm cover
        footing_moment_kNm = axial_footing_load * footing_width_m / 8.0
        As_req_mm2 = (footing_moment_kNm * 1e6) / (0.9 * 400.0 * 0.9 * d_eff_mm)
        bar_area_15M = 200.0
        n_bars = max(3, math.ceil(As_req_mm2 / bar_area_15M))
        bar_spacing_mm = round((footing_width_m * 1000.0 - 150.0) / (n_bars - 1), 0)
        dev_length_mm = round(0.45 * 400.0 / math.sqrt(30.0) * 16.0 / 25.0 * 25.0, 0)  # simplified ld for 15M, f'c=30

        # 5. CIVL 354: equivalent timber check — SPF No.1 Fb = 11.8 MPa
        timber_Sx_req_cm3 = (max_moment_kNm * 1e6) / 11.8 / 1e3
        timber_feasible = timber_Sx_req_cm3 <= 4000.0

        # ============ QUANTITY SURVEYING & FINANCIAL CONTROL ============

        # 10. ESTM 262: takeoff
        total_mass_kg = selected_profile["mass_kg_m"] * span
        concrete_volume_m3 = footing_width_m ** 2 * footing_depth_m
        rebar_mass_kg = n_bars * footing_width_m * 1.57  # 15M = 1.57 kg/m
        excavation_volume_m3 = (footing_width_m + 1.0) ** 2 * footing_depth_m * soil["excavation_factor"]

        # 11. ESTM 360: costed estimate (5% steel waste)
        material_cost = total_mass_kg * self.steel_cost_per_kg * 1.05
        concrete_cost = concrete_volume_m3 * self.concrete_cost_per_m3
        rebar_cost = rebar_mass_kg * self.rebar_cost_per_kg
        labor_hours = (total_mass_kg * 0.02) + 1.5 + concrete_volume_m3 * 1.2
        labor_cost = labor_hours * self.labor_rate_per_hr
        equipment_cost = excavation_volume_m3 * 18.0
        subtotal = material_cost + concrete_cost + rebar_cost + labor_cost + equipment_cost
        bid_total = subtotal * 1.15  # 15% OH&P

        # 12. CIVL 356: PV of LD exposure, simple ROI vs contract value
        days_overrun = max(0, actual_days - self.baseline_days)
        liquidated_damages = min(days_overrun * self.penalty_per_day, project_value * self.contract_cap)
        pv_ld = liquidated_damages / ((1.0 + self.discount_rate) ** (actual_days / 365.0))
        roi_pct = ((project_value - bid_total - liquidated_damages) / max(bid_total, 1.0)) * 100.0

        # ============ PROJECT MANAGEMENT & SCHEDULING CORE ============

        # 13. CIVL 201: WBS phases scaled by scope
        wbs = {
            "1.0 Mobilization (days)": 3,
            "2.0 Excavation (days)": max(2, round(excavation_volume_m3 / 40.0)),
            "3.0 Foundations (days)": max(3, round(concrete_volume_m3 * 2 + 3)),
            "4.0 Steel Erection (days)": max(2, round(total_mass_kg / 250.0) + 2),
            "5.0 Closeout (days)": 2
        }
        # 14. CIVL 315: CPM — serial critical path through all WBS phases
        cpm_duration = sum(wbs.values())
        total_float = max(0, self.baseline_days - cpm_duration)
        # 15. CIVL 316: crane radius must cover half-diagonal of footprint + staging
        crane_radius_m = round(math.hypot(span / 2.0, footing_width_m) + 3.0, 1)
        staging_area_m2 = round(total_mass_kg / 50.0 + 20.0, 1)

        # ============ LEGAL, CONTRACTS & SAFETY CORE ============

        legal = {
            "Schedule Delay (Days)": days_overrun,
            "Liquidated Damages Assessed (CAD)": round(liquidated_damages, 2),
            "LD Cap Applied": liquidated_damages >= project_value * self.contract_cap and days_overrun > 0
        }
        # 17. CIVL 212: tort/ethics envelope
        ethics = {
            "Duty of Care Standard": "CCDC 2 / APEGA Code of Ethics",
            "Professional Review Required": bool(required_Sx_cm3 > 800.0 or soil["risk"].startswith("High"))
        }
        # 18. CIVL 112: hazard flags from geometry & soil
        hazards = []
        if footing_depth_m * soil["excavation_factor"] > 1.2:
            hazards.append("Deep excavation — shoring/trench box required (OHS Part 32)")
        if soil["risk"].startswith("High"):
            hazards.append("Unstable soil — slope benching & daily inspection")
        if selected_profile["depth_mm"] >= 310:
            hazards.append("Heavy steel pick — certified rigging & tag lines")
        if not hazards:
            hazards.append("Standard site controls sufficient")

        # ============ SURVEYING, GEOMATICS & DIGITAL GRAPHICS ============

        # 19. SURV 200: closed traverse around footprint; closure = 0 by construction
        traverse = [
            {"leg": "A-B", "azimuth_deg": 90.0,  "distance_m": round(span, 3)},
            {"leg": "B-C", "azimuth_deg": 180.0, "distance_m": round(footing_width_m * 2, 3)},
            {"leg": "C-D", "azimuth_deg": 270.0, "distance_m": round(span, 3)},
            {"leg": "D-A", "azimuth_deg": 0.0,   "distance_m": round(footing_width_m * 2, 3)}
        ]
        # 20. SURV 300: map local origin to UTM Zone 11N (SAIT campus reference)
        utm_origin = {"zone": "11N", "easting_m": 706500.0, "northing_m": 5662500.0}
        # 21. CIVL 101: model grid spacing for BIM reference planes
        grid_spacing_m = round(span / 4.0, 2)

        # ============ APPLIED SCIENCES & DATA SYSTEMS ============

        # 22. MATH 238: shared solver constants surfaced for traceability
        math_core = {
            "Governing Beam Equation": "M(x) = (P/2)x for 0<=x<=L/2",
            "Deflection Closed Form": "delta = P*L^3 / (48*E*I)",
            "Matrix Solve Dimension": 2  # [R_A, R_B] equilibrium system
        }
        # 23. CIVL 115: mix design — w/c from target f'c=30 MPa
        wc_ratio = 0.45
        cement_kg = round(concrete_volume_m3 * 350.0, 1)
        water_kg = round(cement_kg * wc_ratio, 1)

        # ============ CIVL 201-CAD: UNIVERSAL PARAMETRIC .SCR PIPELINE ============
        cad_script = self.generate_scr_payload(
            span, selected_profile, footing_width_m, footing_depth_m,
            n_bars, bar_spacing_mm, grid_spacing_m
        )

        return {
            "STATICS_AND_STRUCTURES": {
                "STCS 200 — Statics & Mechanics": {
                    "Reaction R_A = R_B (kN)": round(reaction_kN, 2),
                    "Max Shear V (kN)": round(shear_max_kN, 2),
                    "Max Bending Moment (kNm)": round(max_moment_kNm, 2)
                },
                "SMTL 246 — Strength of Materials": {
                    "Required Sx (cm³)": round(required_Sx_cm3, 2),
                    "Flexural Stress (MPa)": round(flexural_stress_MPa, 1),
                    "Deflection (mm)": round(deflection_mm, 2),
                    "Deflection Limit L/360 (mm)": round(deflection_limit_mm, 2),
                    "Deflection OK": deflection_mm <= deflection_limit_mm
                },
                "CIVL 351 — Structural Steel Design": {
                    "Selected Profile": selected_profile["designation"],
                    "Ix (10⁶ mm⁴)": selected_profile["Ix_1e6mm4"],
                    "Section Depth (mm)": selected_profile["depth_mm"]
                },
                "CIVL 353 — Reinforced Concrete Design": {
                    "As Required (mm²)": round(As_req_mm2, 1),
                    "15M Bars": n_bars,
                    "Bar Spacing (mm)": bar_spacing_mm,
                    "Development Length (mm)": dev_length_mm
                },
                "CIVL 354 — Wood & Timber Design": {
                    "Equivalent Timber Sx (cm³)": round(timber_Sx_req_cm3, 1),
                    "Timber Alternative Feasible": timber_feasible
                }
            },
            "GEOTECHNICAL_AND_HYDRAULICS": {
                "CIVL 226 — Soil Mechanics": {
                    "USCS Classification": soil["uscs"],
                    "Unit Weight (kN/m³)": soil["unit_weight_kNm3"],
                    "Effective Stress @ Base (kPa)": round(effective_stress_kPa, 2),
                    "Risk Characterization": soil["risk"]
                },
                "CIVL 326 — Foundation Engineering": {
                    "Footing Width (m)": round(footing_width_m, 2),
                    "Footing Depth (m)": round(footing_depth_m, 2),
                    "Lateral Earth Pressure Ka·γ·z (kPa)": round(lateral_pressure_kPa, 2)
                },
                "CIVL 242 — Fluid Mechanics & Hydraulics": {
                    "Drain Pipe Capacity (m³/hr)": round(pipe_capacity_m3_hr, 2),
                    "Pipe Adequate": pipe_capacity_m3_hr >= runoff_m3_hr
                },
                "CIVL 342 — Environmental & Municipal": {
                    "Catchment Area (m²)": round(catchment_area_m2, 1),
                    "Design Runoff Q=CiA (m³/hr)": round(runoff_m3_hr, 2)
                }
            },
            "QUANTITY_AND_FINANCE": {
                "ESTM 262 — Material Take-Off": {
                    "Steel Mass (kg)": round(total_mass_kg, 2),
                    "Concrete Volume (m³)": round(concrete_volume_m3, 2),
                    "Rebar Mass (kg)": round(rebar_mass_kg, 2),
                    "Excavation Volume (m³)": round(excavation_volume_m3, 2)
                },
                "ESTM 360 — Cost Estimating & Tendering": {
                    "Labour Hours": round(labor_hours, 1),
                    "Direct Cost Subtotal (CAD)": round(subtotal, 2),
                    "Bid Total incl. 15% OH&P (CAD)": round(bid_total, 2)
                },
                "CIVL 356 — Construction Economics": {
                    "PV of LD Exposure (CAD)": round(pv_ld, 2),
                    "Projected ROI (%)": round(roi_pct, 1)
                }
            },
            "PROJECT_MANAGEMENT": {
                "CIVL 201 — WBS": wbs,
                "CIVL 315 — CPM Scheduling": {
                    "Critical Path Duration (days)": cpm_duration,
                    "Total Float vs Baseline (days)": total_float,
                    "Schedule Critical": total_float == 0
                },
                "CIVL 316 — Operations & Logistics": {
                    "Min Crane Radius (m)": crane_radius_m,
                    "Staging Area (m²)": staging_area_m2
                }
            },
            "LEGAL_AND_SAFETY": {
                "CIVL 312 — Construction Law & Contracts": legal,
                "CIVL 212 — Business Law & Ethics": ethics,
                "CIVL 112 — Safety Management": {"Hazard Flags": hazards}
            },
            "SURVEYING_AND_GRAPHICS": {
                "SURV 200 — Surveying Principles": {
                    "Closed Traverse": traverse,
                    "Closure Error (m)": 0.0
                },
                "SURV 300 — Geomatics & GIS": utm_origin,
                "CIVL 101 — Digital Graphics & BIM": {"Reference Grid Spacing (m)": grid_spacing_m}
            },
            "APPLIED_SCIENCES_AND_DATA": {
                "MATH 238 — Technical Mathematics": math_core,
                "CIVL 115 — Materials Science": {
                    "Target f'c (MPa)": 30,
                    "W/C Ratio": wc_ratio,
                    "Cement (kg)": cement_kg,
                    "Water (kg)": water_kg
                },
                "COMP 261 — NLP Systems": {
                    "Parsed Span (m)": span,
                    "Parsed Load (kN)": load,
                    "Detected Soil": soil_key
                }
            },
            "AUTOCAD_SCRIPT_PAYLOAD": cad_script
        }

    # ------------------------------------------------------------------
    # Universal Parametric CAD Pipeline (CIVL 201 / CIVL 101)
    # ------------------------------------------------------------------
    def generate_scr_payload(self, span, profile, footing_width_m, footing_depth_m,
                             n_bars, bar_spacing_mm, grid_spacing_m):
        L = span * 1000.0
        d = float(profile["depth_mm"])
        fw = footing_width_m * 1000.0
        fd = footing_depth_m * 1000.0
        exc_off = 500.0  # excavation boundary offset
        dim_off = 600.0  # dimension line offset

        lines = [
            "; --- SAIT UNIVERSAL PARAMETRIC CAD PAYLOAD ---",
            f"; Beam {profile['designation']} span {span:.2f} m | Footing {footing_width_m:.2f} x {footing_depth_m:.2f} m",
            "UNITS 2 4 1 4 0 N",
            "OSNAP OFF",
            "; --- LAYER STANDARDS ---",
            "-LAYER M Structural_Steel C 3 Structural_Steel ",
            "-LAYER M Foundation_Concrete C 4 Foundation_Concrete ",
            "-LAYER M Reinforcement_Rebar C 1 Reinforcement_Rebar ",
            "-LAYER M Annotations_Dimensions C 7 Annotations_Dimensions ",
            "; --- STRUCTURAL AXIS GRID (XLINE) ---",
            "-LAYER S Annotations_Dimensions ",
        ]
        n_grids = int(span / grid_spacing_m) + 1
        for i in range(n_grids):
            x = round(i * grid_spacing_m * 1000.0, 1)
            lines.append(f"XLINE V {x},0 ")
        lines += [
            "; --- STEEL BEAM SECTIONAL PROFILE (elevation) ---",
            "-LAYER S Structural_Steel ",
            f"PLINE 0,0 {L},0 {L},{d} 0,{d} C",
            f"; flanges & web centreline of {profile['designation']}",
            f"LINE 0,{d / 2:.1f} {L},{d / 2:.1f} ",
            "; --- FOUNDATION FOOTING & EXCAVATION ---",
            "-LAYER S Foundation_Concrete ",
            f"RECTANG 0,{-fd:.1f} {fw:.1f},0",
            f"RECTANG {L - fw:.1f},{-fd:.1f} {L:.1f},0",
            f"; excavation boundary at {exc_off:.0f} mm offset",
            f"RECTANG {-exc_off:.1f},{-(fd + exc_off):.1f} {fw + exc_off:.1f},0",
            f"RECTANG {L - fw - exc_off:.1f},{-(fd + exc_off):.1f} {L + exc_off:.1f},0",
            "; --- REINFORCEMENT REBAR (15M bottom mat) ---",
            "-LAYER S Reinforcement_Rebar ",
        ]
        for i in range(n_bars):
            x0 = 75.0 + i * bar_spacing_mm
            if x0 > fw - 75.0:
                break
            lines.append(f"LINE {x0:.1f},{-(fd - 75.0):.1f} {x0:.1f},{-75.0:.1f} ")
        lines += [
            "; --- DIMENSIONAL ANNOTATIONS (DIMLINEAR) ---",
            "-LAYER S Annotations_Dimensions ",
            f"DIMLINEAR 0,{d} {L},{d} {L / 2:.1f},{d + dim_off:.1f}",
            f"DIMLINEAR 0,{-fd:.1f} {fw:.1f},{-fd:.1f} {fw / 2:.1f},{-(fd + dim_off):.1f}",
            f"DIMLINEAR 0,0 0,{d} {-dim_off:.1f},{d / 2:.1f}",
            "ZOOM E",
            "; --- END OF MATRIX GENERATION ---",
            ""
        ]
        return "\n".join(lines)


if __name__ == "__main__":
    engine = SAITUnifiedLogicEngine()
    output = engine.execute_master_dictation(
        prompt="Optimize structural matrix over a span of 6.0m handling a concentrated load of 75kN built directly over soft_silt conditions.",
        project_value=300000.0,
        actual_days=68
    )
    print(json.dumps(output, indent=2))
