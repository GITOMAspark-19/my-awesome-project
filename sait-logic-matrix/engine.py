"""SAIT Cross-Disciplinary Logic Matrix — Unified Calculation Engine.

Integrates the SAIT Civil Engineering Technology curriculum into a single
multi-variable feedback loop:
  STCS 200 / SMTL 246 / CIVL 351 — statics & structural steel design
  CIVL 226 / CIVL 326           — geotechnical footing sizing
  ESTM 262 / ESTM 360 / CIVL 356 — estimating & cost takeoff
  CIVL 312 / CIVL 315           — contracts, CPM & liquidated damages
  CIVL 201                      — parametric AutoCAD .SCR generation
  COMP 261                      — natural-language parsing gateway
"""

import re
import math
import json


class SAITUnifiedLogicEngine:
    def __init__(self, steel_cost_per_kg=2.80, labor_rate_per_hr=45.00, baseline_days=60, penalty_per_day=1500, contract_cap=0.10):
        self.steel_cost_per_kg = steel_cost_per_kg
        self.labor_rate_per_hr = labor_rate_per_hr
        self.baseline_days = baseline_days
        self.penalty_per_day = penalty_per_day
        self.contract_cap = contract_cap

        # SMTL 246 / CIVL 351: Steel Section Modulus (Sx in cm³)
        self.steel_profiles = [
            {"designation": "W150x22", "mass_kg_m": 22.0, "Sx_cm3": 174.0},
            {"designation": "W200x36", "mass_kg_m": 35.9, "Sx_cm3": 342.0},
            {"designation": "W250x45", "mass_kg_m": 44.8, "Sx_cm3": 535.0},
            {"designation": "W310x60", "mass_kg_m": 59.7, "Sx_cm3": 844.0},
            {"designation": "W360x79", "mass_kg_m": 78.7, "Sx_cm3": 1280.0}
        ]

        # CIVL 226 / CIVL 326: Geotechnical Soil Parameters
        self.soil_registry = {
            "dense_gravel":  {"bearing_capacity_kPa": 400, "excavation_factor": 1.0, "risk": "Low"},
            "stiff_clay":    {"bearing_capacity_kPa": 150, "excavation_factor": 1.4, "risk": "Medium"},
            "soft_silt":     {"bearing_capacity_kPa": 75,  "excavation_factor": 1.9, "risk": "High-Unstable"},
            "loose_sand":    {"bearing_capacity_kPa": 100, "excavation_factor": 1.2, "risk": "Medium-Sifting"}
        }

    def execute_master_dictation(self, prompt: str, project_value: float, actual_days: int):
        # 1. COMP 261 / NLP Parsing
        span_match = re.search(r'(?:span of\s*|span\s*[:=]?\s*)(\d+(?:\.\d+)?)', prompt, re.IGNORECASE)
        load_match = re.search(r'(?:load of\s*|load\s*[:=]?\s*)(\d+(?:\.\d+)?)', prompt, re.IGNORECASE)

        detected_soil = "stiff_clay"
        for soil in self.soil_registry:
            if soil in prompt.lower() or soil.replace("_", " ") in prompt.lower():
                detected_soil = soil
                break

        span = float(span_match.group(1)) if span_match else 5.0
        load = float(load_match.group(1)) if load_match else 50.0

        # 2. STCS 200 & SMTL 246: Statics & Structural Steel Design Mechanics
        # M_max = P*L/4 (simply supported beam, central point load)
        max_moment_kNm = (load * span) / 4.0
        # sigma_allow = Fy / SF = 345 MPa / 1.67
        allowable_stress_Pa = (345 * 1e6) / 1.67
        # Sx_req = M / sigma_allow, converted to cm³
        required_Sx_cm3 = ((max_moment_kNm * 1000.0) / allowable_stress_Pa) * 1e6

        selected_profile = None
        for profile in self.steel_profiles:
            if profile["Sx_cm3"] >= required_Sx_cm3:
                selected_profile = profile
                break
        if not selected_profile:
            raise ValueError("Load profile breaches material limits.")

        # 3. ESTM 262 / ESTM 360 / CIVL 356: Estimating & Cost Takeoff
        total_mass_kg = selected_profile["mass_kg_m"] * span
        material_cost = total_mass_kg * self.steel_cost_per_kg * 1.05  # 5% Waste
        labor_hours = (total_mass_kg * 0.02) + 1.5
        labor_cost = labor_hours * self.labor_rate_per_hr
        structural_subtotal = material_cost + labor_cost

        # 4. CIVL 226 / CIVL 326: Geotechnical Sizing Logic
        # A_req = (P_axial * SF) / q_allow ; B = sqrt(A) (square footing)
        soil = self.soil_registry[detected_soil]
        axial_footing_load = load * 2.0
        required_area_m2 = (axial_footing_load * 2.5) / soil["bearing_capacity_kPa"]
        footing_width_m = math.sqrt(required_area_m2)
        footing_depth_m = 0.5 * soil["excavation_factor"]

        # 5. CIVL 312 / CIVL 315: Legal & Critical Path Method Penalty Engine
        # LD = min(overrun * rate, contract_cap * project_value)
        days_overrun = max(0, actual_days - self.baseline_days)
        liquidated_damages = min(days_overrun * self.penalty_per_day, project_value * self.contract_cap)

        # 6. CIVL 201: Parametric Scripting Generator (.SCR Payload)
        depth_map = {"W150x22": 150, "W200x36": 200, "W250x45": 250, "W310x60": 310, "W360x79": 360}
        beam_depth = depth_map.get(selected_profile['designation'], 200)

        cad_script = [
            f"; --- SYSTEM AUTOMATION PAYLOAD ---",
            f"UNITS 2 4 1 4 0 N",
            f"-LAYER M Structural_Steel C 3  ",
            f"RECTANG 0,0 {span * 1000},{beam_depth}",
            f"-LAYER M Foundation_Concrete C 4  ",
            f"RECTANG 0,0 {footing_width_m * 1000},-{footing_depth_m * 1000}",
            f"ZOOM E",
            f"; --- END OF MATRIX GENERATION ---"
        ]

        return {
            "STRUCTURAL_METRICS": {
                "Selected Profile": selected_profile["designation"],
                "Bending Moment (kNm)": round(max_moment_kNm, 2),
                "Required Sx (cm³)": round(required_Sx_cm3, 2)
            },
            "QUANTITY_TAKE_OFF": {
                "Total Steel Mass (kg)": round(total_mass_kg, 2),
                "Total Cost (CAD)": round(structural_subtotal, 2)
            },
            "GEOTECHNICAL_ANALYSIS": {
                "Footing Width (m)": round(footing_width_m, 2),
                "Footing Depth (m)": round(footing_depth_m, 2),
                "Risk Characterization": soil["risk"]
            },
            "LEGAL_COMPLIANCE": {
                "Schedule Delay (Days)": days_overrun,
                "Liquidated Damages Assessed (CAD)": round(liquidated_damages, 2)
            },
            "AUTOCAD_SCRIPT_PAYLOAD": "\n".join(cad_script)
        }


if __name__ == "__main__":
    engine = SAITUnifiedLogicEngine()
    output = engine.execute_master_dictation(
        prompt="Optimize structural matrix over a span of 6.0m handling a concentrated load of 75kN built directly over soft_silt conditions.",
        project_value=300000.0,
        actual_days=68
    )
    print(json.dumps(output, indent=2))
