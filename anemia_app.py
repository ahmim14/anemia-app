import html
import math
from typing import Any

import streamlit as st


st.set_page_config(
    page_title="AnemiaDx",
    page_icon="🩸",
    layout="centered",
    initial_sidebar_state="expanded",
)


# ============================================================
# STYLING
# ============================================================
st.markdown(
    """
    <style>
        .block-container {
            max-width: 1050px;
            padding-top: 2rem;
            padding-bottom: 4rem;
        }

        [data-testid="stSidebar"] {
            background: #f8fafc;
            border-right: 1px solid #e2e8f0;
        }

        [data-testid="stSidebar"] * {
            color: #0f172a;
        }

        .sidebar-title {
            color: #0f172a !important;
            font-size: 1.3rem;
            font-weight: 850;
            margin: 0.2rem 0 0.9rem 0;
        }

        .app-header {
            position: relative;
            overflow: hidden;
            padding: 1.8rem 1.9rem;
            margin-bottom: 0.8rem;
            border-radius: 22px;
            border: 1px solid rgba(239, 68, 68, 0.28);
            background:
                radial-gradient(circle at 92% 10%, rgba(239, 68, 68, 0.24), transparent 34%),
                radial-gradient(circle at 8% 90%, rgba(127, 29, 29, 0.18), transparent 38%),
                linear-gradient(135deg, rgba(15, 23, 42, 0.98), rgba(30, 41, 59, 0.96));
            box-shadow: 0 18px 45px rgba(15, 23, 42, 0.24);
        }

        .app-title {
            position: relative;
            z-index: 1;
            font-size: clamp(3.3rem, 7vw, 5.2rem);
            font-weight: 950;
            letter-spacing: -0.075em;
            line-height: 0.95;
            margin: 0;
            padding-right: 0.15em;
            background: linear-gradient(90deg, #fecaca 0%, #ef4444 38%, #dc2626 68%, #991b1b 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            filter: drop-shadow(0 5px 18px rgba(220, 38, 38, 0.22));
        }

        .app-subtitle {
            position: relative;
            z-index: 1;
            color: #e2e8f0 !important;
            font-size: 1.08rem;
            line-height: 1.55;
            margin: 0.75rem 0 0.25rem 0;
            max-width: 760px;
        }

        .build-label {
            position: relative;
            z-index: 1;
            display: inline-block;
            margin-top: 0.65rem;
            padding: 5px 10px;
            border-radius: 999px;
            border: 1px solid rgba(254, 202, 202, 0.28);
            background: rgba(127, 29, 29, 0.35);
            color: #fecaca !important;
            font-size: 0.76rem;
            font-weight: 800;
            letter-spacing: 0.06em;
            text-transform: uppercase;
        }

        .next-card {
            padding: 1rem 1.05rem;
            border-radius: 16px;
            border: 1px solid #991b1b;
            background: linear-gradient(135deg, #991b1b, #450a0a);
            box-shadow: 0 8px 22px rgba(127, 29, 29, 0.18);
            margin: 0.25rem 0 1.25rem 0;
        }

        .next-card-label {
            color: #fecaca !important;
            font-size: 0.72rem;
            font-weight: 850;
            letter-spacing: 0.09em;
            text-transform: uppercase;
        }

        .next-card-value {
            color: #ffffff !important;
            font-size: 1.02rem;
            font-weight: 800;
            line-height: 1.45;
            margin-top: 0.35rem;
        }

        .summary-card {
            padding: 1.15rem 1.25rem;
            border: 1px solid #334155;
            border-radius: 17px;
            background: rgba(15, 23, 42, 0.38);
            margin: 0.7rem 0;
        }

        .summary-label {
            color: #94a3b8;
            font-size: 0.75rem;
            font-weight: 850;
            letter-spacing: 0.07em;
            text-transform: uppercase;
            margin-bottom: 0.4rem;
        }

        .summary-value {
            color: #f8fafc;
            font-size: 1.08rem;
            font-weight: 750;
            line-height: 1.55;
        }

        .iron-pattern {
            padding: 0.95rem 1.05rem;
            margin: 0.65rem 0;
            border-radius: 14px;
            border-left: 5px solid #b91c1c;
            background: rgba(185, 28, 28, 0.10);
        }

        .iron-pattern-title {
            font-weight: 850;
            margin-bottom: 0.25rem;
        }

        .mixed-card {
            padding: 0.95rem 1.05rem;
            border-radius: 14px;
            border: 1px solid #d97706;
            background: rgba(245, 158, 11, 0.11);
            margin: 0.65rem 0;
        }

        .etiology-card {
            padding: 1rem 1.05rem;
            margin: 0.75rem 0 0.35rem 0;
            border-radius: 16px;
            border: 1px solid #475569;
            background: #111827;
        }

        .etiology-title {
            color: #f8fafc !important;
            font-size: 1.04rem;
            font-weight: 850;
            line-height: 1.4;
        }

        .evidence-chip {
            display: inline-block;
            padding: 5px 10px;
            margin: 5px 6px 0 0;
            border-radius: 999px;
            background: #e2e8f0 !important;
            border: 1px solid #94a3b8;
            color: #0f172a !important;
            font-size: 0.78rem;
            font-weight: 750;
        }

        .confidence-strong,
        .confidence-supported,
        .confidence-possible {
            display: inline-block;
            padding: 5px 10px;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 850;
            white-space: nowrap;
        }

        .confidence-strong { background: #dcfce7; color: #166534 !important; }
        .confidence-supported { background: #dbeafe; color: #1d4ed8 !important; }
        .confidence-possible { background: #fef3c7; color: #92400e !important; }

        div[data-testid="stExpander"] { border-radius: 14px; }
        div[data-testid="stMetric"] {
            border: 1px solid rgba(148, 163, 184, 0.25);
            padding: 0.75rem;
            border-radius: 12px;
        }
        div.stButton > button { border-radius: 11px; font-weight: 700; }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# HELPERS
# ============================================================
def to_float(value: str | None) -> float | None:
    cleaned = (value or "").strip()
    if cleaned == "":
        return None
    try:
        return float(cleaned)
    except ValueError:
        return None


def fmt(value: Any, digits: int = 1, suffix: str = "") -> str:
    if value is None:
        return "—"
    try:
        return f"{float(value):.{digits}f}{suffix}"
    except (TypeError, ValueError):
        return f"{value}{suffix}"


def selected(value: str | None) -> str | None:
    return None if value in (None, "", "Select...", "Select…") else value


def known_choice(value: str | None) -> bool:
    return value not in (None, "Unknown")


def safe_text(value: Any) -> str:
    return html.escape(str(value))


def dedupe_lines(lines: list[str]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for line in lines:
        cleaned = (line or "").strip()
        if cleaned and cleaned not in seen:
            seen.add(cleaned)
            result.append(cleaned)
    return result


def clean_evidence(values: list[Any]) -> list[str]:
    """Remove empty or unknown values before rendering support bubbles."""
    cleaned: list[str] = []
    for value in values:
        text = str(value).strip()
        if not text:
            continue
        if "unknown" in text.lower():
            continue
        if text in {"None", "—"}:
            continue
        cleaned.append(text)
    return dedupe_lines(cleaned)


def add_dx(
    items: list[dict[str, Any]],
    title: str,
    rationale: str,
    evidence: list[Any] | None = None,
    workup: list[str] | None = None,
    confidence: str = "Possible",
    priority: int = 50,
) -> None:
    items.append(
        {
            "title": title,
            "rationale": rationale,
            "evidence": clean_evidence(evidence or []),
            "workup": workup or [],
            "confidence": confidence,
            "priority": priority,
        }
    )


def dedupe_dx(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[str] = set()
    result: list[dict[str, Any]] = []
    for item in items:
        if item["title"] not in seen:
            seen.add(item["title"])
            result.append(item)
    return result


def maturation_factor(hct: float | None) -> float | None:
    if hct is None:
        return None
    if hct >= 40:
        return 1.0
    if hct >= 30:
        return 1.5
    if hct >= 20:
        return 2.0
    return 2.5


def field_style(label: str, status: str) -> str:
    palette = {
        "abnormal": ("#dc2626", "rgba(220, 38, 38, 0.18)"),
        "borderline": ("#d97706", "rgba(245, 158, 11, 0.18)"),
        "normal": ("#16a34a", "rgba(34, 197, 94, 0.14)"),
    }
    if status not in palette:
        return ""
    border, background = palette[status]
    return (
        f'input[aria-label="{label}"] {{'
        f'background: {background} !important;'
        f'border: 2px solid {border} !important;'
        f'box-shadow: 0 0 0 1px {border}33 !important;'
        f'}}'
    )


def inject_input_highlights(
    hb: float | None,
    sex: str | None,
    ferritin: float | None,
    tsat: float | None,
    b12: float | None,
    folate: float | None,
    tsh: float | None,
    egfr: float | None,
) -> None:
    rules: list[str] = []

    if hb is not None and sex is not None:
        low_hb = (sex == "Female" and hb < 12) or (sex == "Male" and hb < 13)
        rules.append(field_style("Hemoglobin (g/dL)", "abnormal" if low_hb else "normal"))

    if ferritin is not None:
        status = "abnormal" if ferritin < 30 else "borderline" if ferritin < 100 else "normal"
        rules.append(field_style("Ferritin (ng/mL)", status))

    if tsat is not None:
        rules.append(field_style("Transferrin Saturation (%)", "abnormal" if tsat < 20 else "normal"))

    if b12 is not None:
        status = "abnormal" if b12 < 200 else "borderline" if b12 < 300 else "normal"
        rules.append(field_style("Vitamin B12 (pg/mL)", status))

    if folate is not None:
        rules.append(field_style("Folate (ng/mL)", "abnormal" if folate < 4 else "normal"))

    if tsh is not None:
        rules.append(field_style("TSH (μIU/mL)", "abnormal" if tsh > 5 or tsh < 0.4 else "normal"))

    if egfr is not None:
        status = "abnormal" if egfr < 60 else "borderline" if egfr < 90 else "normal"
        rules.append(field_style("eGFR (mL/min/1.73m²)", status))

    if rules:
        st.markdown("<style>" + "".join(rules) + "</style>", unsafe_allow_html=True)


def missing_vitamin_tests(known: dict[str, bool]) -> list[str]:
    """Request only vitamin results that have not already been entered."""
    if not known["b12"] and not known["folate"]:
        return ["Check vitamin B12 and folate"]
    if not known["b12"]:
        return ["Check vitamin B12"]
    if not known["folate"]:
        return ["Check folate"]
    return []


# Morphology and exposure associations guide evaluation, not a definitive diagnosis.
# Sources: Merck Manual, Evaluation of Anemia / Overview of Hemolytic Anemia /
# Megaloblastic Macrocytic Anemias; MHRA metformin B12 safety update;
# DailyMed prescribing information for linezolid and valproate.
# https://www.merckmanuals.com/professional/hematology/anemias-caused-by-hemolysis/overview-of-hemolytic-anemia
# https://www.merckmanuals.com/professional/hematology/anemias-caused-by-deficient-erythropoiesis/megaloblastic-macrocytic-anemias
# https://www.gov.uk/drug-safety-update/metformin-and-reduced-vitamin-b12-levels-new-advice-for-monitoring-patients-at-risk
# https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=6e70e63b-bfd5-478d-a8ee-8ba22c9efabd
# https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=cef3e335-5891-412f-89c4-79fcd2f145b7
SMEAR_FINDINGS = [
    "Blasts", "Schistocytes", "Dysplasia", "Target cells", "Spherocytes",
    "Macro-ovalocytes / hypersegmented neutrophils", "Other abnormality",
]
MARROW_SUPPRESSIVE_EXPOSURES = {
    "Chemotherapy / antimetabolites", "Hydroxyurea", "Folate-antagonist medication",
    "Linezolid", "Valproate", "Marrow-toxic antiviral",
}


def evaluation_gaps(inputs: dict[str, Any], known: dict[str, bool],
                    folate_status: dict[str, Any], marrow_response: str) -> list[str]:
    gaps = missing_vitamin_tests(known)
    if folate_status["rbc_needs_reference"]:
        gaps.append("Review the RBC folate laboratory lower reference limit")
    if folate_status["discordant"]:
        gaps.append("Review discordant serum and RBC folate results with B12 status")
    if inputs["b12"] is not None and 200 <= inputs["b12"] < 300:
        gaps.append("Consider methylmalonic acid to clarify borderline B12 status")
    if not known["retic_any"]:
        gaps.append("Reticulocyte count or RPI")
    elif marrow_response == "Unknown":
        gaps.append("Calculate RPI using a numeric reticulocyte count and hematocrit to assess the marrow response")
    for key, label in (("ferritin", "Check ferritin"), ("tsat", "Check TSAT"),
                       ("tsh", "TSH"), ("egfr", "eGFR or creatinine")):
        if not known[key]:
            gaps.append(label)
    if not known["smear"]:
        gaps.append("Peripheral smear result")
    if not known["hemo_complete"]:
        missing = [label for key, label in (("ldh", "LDH"), ("haptoglobin", "haptoglobin"),
                   ("indirect_bili", "indirect bilirubin")) if not known[key]]
        gaps.append("Check " + ", ".join(missing) + " to complete hemolysis assessment")
    return dedupe_lines(gaps)


def smear_reasoning(findings: list[str], mcv_cat: str | None) -> dict[str, Any]:
    result: dict[str, Any] = {"diagnoses": [], "steps": [], "referrals": [], "alerts": []}
    def candidate(title, rationale, finding, workup, priority):
        add_dx(result["diagnoses"], title, rationale, [finding + " on smear"], workup, "Possible", priority)
        result["steps"].extend(workup)
    if "Blasts" in findings:
        candidate("Suspected acute leukemia or other marrow malignancy",
                  "Reported circulating blasts require prompt expert confirmation and evaluation for a hematologic malignancy; morphology alone does not establish the diagnosis.",
                  "Blasts", ["Arrange urgent hematology assessment for reported blasts", "Review the full CBC, differential, and blast morphology; hematology may direct flow cytometry and marrow evaluation"], 0)
        result["referrals"].append("Urgent hematology assessment: reported blasts on the peripheral smear.")
        result["alerts"].append("Blasts are reported on the smear. Arrange urgent hematology assessment; do not wait for completion of the routine anemia workup.")
    if "Schistocytes" in findings:
        candidate("Fragmentation hemolysis: microangiopathic or mechanical causes",
                  "Schistocytes raise concern for red-cell fragmentation, including TMA, DIC, or mechanical hemolysis. They do not by themselves establish TTP.",
                  "Schistocytes", ["Arrange prompt assessment of schistocytes with platelet count, renal function, and hemolysis testing", "Assess for TMA, DIC, or mechanical hemolysis; consider coagulation studies and valve/device history", "Seek urgent hematology input if TMA is suspected; evaluation should not await all confirmatory tests"], 1)
        result["referrals"].append("Prompt assessment for schistocytes; urgent hematology input when TMA or clinically significant fragmentation hemolysis is suspected.")
        result["alerts"].append("Schistocytes are reported. Promptly assess platelet count, hemolysis, and renal function; suspected TMA requires urgent evaluation.")
    if "Dysplasia" in findings:
        candidate("Possible myelodysplastic syndrome or other marrow disorder",
                  "Dysplasia raises concern for a marrow disorder, but vitamin deficiencies and treatment effects can mimic dysplastic changes.",
                  "Dysplasia", ["Arrange hematology review of reported dysplasia", "Evaluate nutritional and medication-related mimics before assigning a marrow diagnosis", "Consider marrow examination under hematology guidance"], 9)
        result["referrals"].append("Hematology evaluation for reported dysplasia, including review for reversible mimics.")
    if "Target cells" in findings:
        candidate("Thalassemia trait / hemoglobinopathy" if mcv_cat == "Microcytic (<80)" else "Hemoglobinopathy or liver-related target cells",
                  "Target cells can accompany hemoglobinopathies, liver disease, or a post-splenectomy state. Microcytosis increases consideration of thalassemia; assess iron status as well.",
                  "Target cells", ["Review iron status, RBC count, and hemoglobinopathy or family history", "Consider hemoglobin electrophoresis or HPLC when clinically indicated", "Review liver tests and splenectomy history"], 16 if mcv_cat == "Microcytic (<80)" else 26)
    if "Spherocytes" in findings:
        candidate("Hemolysis with spherocytes: immune or hereditary causes",
                  "Spherocytes can accompany immune hemolysis or hereditary spherocytosis; they are not specific for either cause and can also follow transfusion.",
                  "Spherocytes", ["Check DAT to distinguish immune from nonimmune hemolysis in the clinical context", "Correlate spherocytes with hemolysis testing, family history, and transfusion history", "Consider hematology assessment if hemolysis is confirmed or the cause remains unclear"], 10)
    if "Macro-ovalocytes / hypersegmented neutrophils" in findings:
        candidate("Megaloblastic pattern requiring vitamin and medication assessment",
                  "Macro-ovalocytes or hypersegmented neutrophils suggest impaired DNA synthesis; evaluate B12, folate, and relevant medications without assuming a deficiency from morphology alone.",
                  "Macro-ovalocytes / hypersegmented neutrophils", ["Review B12 and folate results and DNA-synthesis-inhibiting medications", "Consider methylmalonic acid when B12 is borderline or clinical suspicion persists"], 17)
    if "Other abnormality" in findings:
        result["steps"].append("Review the specific reported morphology and seek hematology input if concerning")
    result["steps"] = dedupe_lines(result["steps"])
    return result


def exposure_reasoning(exposures: list[str], mcv_cat: str | None,
                       marrow_response: str, other_cytopenias: str | None,
                       ferritin: float | None, b12: float | None,
                       folate_status: dict[str, Any], rapid_onset: str | None,
                       known: dict[str, bool]) -> dict[str, Any]:
    result: dict[str, Any] = {"diagnoses": [], "steps": [], "notes": []}
    low_response = marrow_response in ("Inadequate response", "Inadequate/low reticulocyte response")
    high_response = marrow_response in ("Appropriate response", "Appropriate/high reticulocyte response")
    macro = mcv_cat == "Macrocytic (>100)"
    bleeding = [x for x in exposures if x in {"NSAIDs / aspirin (chronic)", "Anticoagulant/antiplatelet use"}]
    if bleeding:
        result["notes"].append("Bleeding-risk medication history: " + ", ".join(bleeding) + ". This increases concern for bleeding but does not establish blood loss.")
        result["steps"].append("Assess overt and occult bleeding, medication indication, dose, and CBC trend with the prescribing clinician")
        if (ferritin is not None and ferritin < 30) or high_response or rapid_onset == "Yes":
            add_dx(result["diagnoses"], "Possible medication-associated blood loss", "Bleeding-risk medication use with depleted iron stores, an increased reticulocyte response, or an acute Hb drop supports investigating blood loss; exposure alone is insufficient.", bleeding, ["Assess GI, gynecologic, or other bleeding sources as clinically appropriate"], "Possible", 19)
    b12_risk = [x for x in exposures if x in {"PPI (long-term)", "Metformin (long-term)"}]
    if b12_risk:
        result["notes"].append("Long-term " + ", ".join(b12_risk) + " can contribute to B12 deficiency; confirm with the entered laboratory results.")
        if b12 is None:
            result["steps"].append("Check vitamin B12")
        elif b12 < 300:
            result["steps"].append("Review medication-related B12 risk and assess dietary or malabsorption contributors")
            if b12 >= 200:
                result["steps"].append("Consider methylmalonic acid to clarify borderline B12 status")
        else:
            result["steps"].append("Review duration and indication of B12-risk medications; consider further B12 assessment only if clinical suspicion persists")
    if "Alcohol use (heavy)" in exposures:
        result["notes"].append("Heavy alcohol use may contribute through macrocytosis, nutritional deficiency, liver disease, or marrow suppression.")
        result["steps"].extend(["Assess alcohol intake, nutrition, and liver tests", *missing_vitamin_tests(known)])
        if macro or low_response:
            add_dx(result["diagnoses"], "Possible alcohol-associated macrocytosis or underproduction", "Heavy alcohol use with macrocytosis or an inadequate marrow response may contribute to anemia; nutritional and other causes can coexist.", ["Heavy alcohol use", marrow_response], ["Assess alcohol intake, nutrition, and liver tests"], "Possible", 25)
    drugs = [x for x in exposures if x in MARROW_SUPPRESSIVE_EXPOSURES]
    if drugs:
        result["notes"].append("Potential medication-related macrocytosis or marrow suppression: " + ", ".join(drugs) + ". Correlate with treatment timing and the CBC.")
        result["steps"].append("Review dose, duration, start date, and CBC trend for " + ", ".join(drugs) + " with the treating clinician")
        if macro or low_response or other_cytopenias == "Yes":
            add_dx(result["diagnoses"], "Possible medication-associated macrocytosis or marrow suppression", "The selected medication history and a compatible blood-count pattern support considering a treatment contribution. Do not infer causality from exposure alone.", drugs + [marrow_response], ["Review treatment timing and CBC trends with the prescribing clinician", "Evaluate nutritional and other reversible contributors"], "Possible", 21)
        if "Folate-antagonist medication" in exposures:
            result["steps"].extend(missing_vitamin_tests(known))
            result["steps"].append("Review folate-antagonist effects with the prescribing clinician; toxicity may occur even with a normal folate result")
        if "Linezolid" in exposures:
            result["steps"].append("Review serial CBC monitoring during linezolid therapy with the treating clinician")
    if "Radiation therapy" in exposures:
        result["notes"].append("Radiation involving active marrow may contribute to underproduction; assess the field, dose, and timing.")
        result["steps"].append("Review radiation field, dose, timing, and CBC trend")
        if low_response or other_cytopenias == "Yes":
            add_dx(result["diagnoses"], "Possible radiation-associated marrow suppression", "Radiation involving active marrow may reduce blood-cell production; correlate the cytopenias with radiation field and treatment timing.", ["Radiation therapy", marrow_response], ["Coordinate with the treating oncology team and consider hematology evaluation"], "Possible", 23)
    if "Recent transfusion (last 3 months)" in exposures:
        result["notes"].append("Recent transfusion can alter the CBC and morphology; donor cells may affect hemoglobinopathy testing.")
        result["steps"].append("Review the pretransfusion CBC, transfusion date, and timing of morphology or hemoglobinopathy testing")
    result["steps"] = dedupe_lines(result["steps"])
    return result


def hematology_referral_reasons(
    hb: float | None,
    other_cytopenias: str | None,
    smear_abnormal: str | None,
    ldh: str | None,
    haptoglobin: str | None,
    indirect_bili: str | None,
    diagnoses: list[dict[str, Any]],
    morphology: dict[str, Any] | None = None,
    unexplained_confirmed: bool = False,
) -> list[str]:
    """Use the full differential, including candidates outside the displayed top three."""
    reasons: list[str] = []
    if hb is not None and hb < 7:
        reasons.append("Hemoglobin below 7 g/dL: severe anemia requiring prompt clinical assessment and hematology evaluation, regardless of reported symptoms.")
    if other_cytopenias == "Yes":
        reasons.append("Additional cytopenias or pancytopenia raise concern for a marrow process.")
    morphology = morphology or {"referrals": [], "diagnoses": []}
    reasons.extend(morphology["referrals"])
    if smear_abnormal == "Yes" and not morphology["diagnoses"]:
        reasons.append("Abnormal peripheral smear of unspecified type: review the actual morphology to determine whether hematology evaluation is indicated.")
    if ldh == "High" and haptoglobin == "Low" and indirect_bili == "High":
        reasons.append("Biochemical hemolysis pattern: consider hematology evaluation, especially if severe, unexplained, or associated with abnormal morphology.")
    titles = {item["title"] for item in diagnoses}
    if "Bone marrow process or marrow suppression" in titles:
        reasons.append("Suspected bone marrow process or marrow suppression: consider hematology evaluation, particularly if the inadequate reticulocyte response remains unexplained.")
    if unexplained_confirmed:
        reasons.append("Anemia remains unexplained after the entered baseline tests and clinician-confirmed review: consider hematology evaluation for a marrow or other less common cause.")
    if "Possible medication-associated macrocytosis or marrow suppression" in titles and other_cytopenias == "Yes":
        reasons.append("Possible medication-associated marrow suppression with additional cytopenias: coordinate hematology evaluation with the treating clinician.")
    if "Possible radiation-associated marrow suppression" in titles:
        reasons.append("Possible radiation-associated marrow suppression with an inadequate reticulocyte response or additional cytopenias: consider hematology evaluation in coordination with the treating oncology team.")
    return dedupe_lines(reasons)


def interpret_folate(
    serum: float | None, rbc: float | None, rbc_lower_limit: float | None,
) -> dict[str, Any]:
    """Compare each specimen with its own reference limit; never use serum cutoffs for RBCs."""
    serum_low = None if serum is None else serum < 4
    rbc_low = None if rbc is None or rbc_lower_limit is None else rbc < rbc_lower_limit
    results = [value for value in (serum_low, rbc_low) if value is not None]
    return {
        "low": any(results),
        "discordant": len(results) == 2 and serum_low != rbc_low,
        "rbc_needs_reference": rbc is not None and rbc_lower_limit is None,
        "evidence": ([f"Serum folate {fmt(serum, 1)} ng/mL"] if serum is not None else [])
        + ([f"RBC folate {fmt(rbc, 1)} ng/mL RBC"] if rbc is not None else [])
        + ([f"RBC folate lower reference limit {fmt(rbc_lower_limit, 1)} ng/mL RBC"]
           if rbc is not None and rbc_lower_limit is not None else []),
    }


def build_known(inputs: dict[str, Any]) -> dict[str, bool]:
    known = {
        "ferritin": inputs["ferritin"] is not None,
        "tsat": inputs["tsat"] is not None,
        "b12": inputs["b12"] is not None,
        "folate": inputs["folate"] is not None or inputs.get("rbc_folate") is not None,
        "tsh": inputs["tsh"] is not None,
        "egfr": inputs["egfr"] is not None,
        "ldh": known_choice(inputs["ldh"]),
        "haptoglobin": known_choice(inputs["haptoglobin"]),
        "indirect_bili": known_choice(inputs["indirect_bili"]),
        "retic_pct": inputs["retic_pct"] is not None,
        "retic_qual": known_choice(inputs["retic_qual"]),
        "rpi": inputs["rpi"] is not None,
        "smear": known_choice(inputs["smear_abnormal"]),
    }
    known["iron_complete"] = known["ferritin"] and known["tsat"]
    known["vits_complete"] = known["b12"] and known["folate"]
    known["hemo_complete"] = known["ldh"] and known["haptoglobin"] and known["indirect_bili"]
    known["retic_any"] = known["retic_pct"] or known["retic_qual"] or known["rpi"]
    return known


def interpret_iron_pattern(ferritin: float | None, tsat: float | None) -> dict[str, str] | None:
    if ferritin is None and tsat is None:
        return None
    if ferritin is not None and ferritin < 30:
        if tsat is not None and tsat < 20:
            return {
                "title": "Absolute iron deficiency pattern",
                "description": "Low ferritin with low transferrin saturation strongly supports depleted iron stores.",
            }
        return {
            "title": "Iron deficiency pattern",
            "description": "Ferritin below 30 ng/mL supports depleted iron stores, even when MCV is normal.",
        }
    if ferritin is not None and ferritin >= 100 and tsat is not None and tsat < 20:
        return {
            "title": "Functional iron deficiency pattern",
            "description": "Low transferrin saturation with preserved or elevated ferritin may occur with inflammation or chronic disease.",
        }
    if ferritin is not None and 30 <= ferritin < 100 and tsat is not None and tsat < 20:
        return {
            "title": "Possible iron deficiency or mixed inflammatory pattern",
            "description": "Borderline ferritin with low transferrin saturation may represent iron deficiency, inflammation, or both.",
        }
    if ferritin is not None and ferritin >= 100 and tsat is not None and tsat >= 20:
        return {
            "title": "Iron deficiency not supported by entered studies",
            "description": "The entered ferritin and transferrin saturation do not show a typical iron-deficiency pattern.",
        }
    return {
        "title": "Incomplete iron-study pattern",
        "description": "Enter both ferritin and transferrin saturation for a more specific interpretation.",
    }


def next_most_informative(
    mcv_cat: str | None,
    marrow_response: str,
    known: dict[str, bool],
    smear_abnormal: str | None,
) -> list[str]:
    if mcv_cat == "Microcytic (<80)":
        return ["Complete iron studies with ferritin and TSAT"] if not known["iron_complete"] else ["Assess bleeding source risk as clinically appropriate"]
    if mcv_cat == "Normocytic (80–100)":
        if not known.get("retic_interpretable", known["retic_any"]):
            return ["Reticulocyte count or RPI"]
        if marrow_response in ("Appropriate response", "Appropriate/high reticulocyte response"):
            missing: list[str] = []
            if not known["hemo_complete"]:
                missing.append("Complete hemolysis markers")
            if not known["smear"]:
                missing.append("Peripheral smear review")
            return missing or ["Differentiate blood loss from hemolysis"]
        return ["Evaluate iron status, kidney function, and inflammation; assess marrow causes if the anemia remains unexplained after the initial evaluation"]
    if mcv_cat == "Macrocytic (>100)":
        if not known["vits_complete"]:
            return missing_vitamin_tests(known)
        if not known["tsh"]:
            return ["TSH"]
        if not known["smear"]:
            return ["Peripheral smear result"]
        return ["Review medications, alcohol exposure, liver disease, and marrow causes"]
    return ["Select an MCV category"]


def progressive_tree_dot(
    mcv_cat: str | None,
    marrow_response: str,
    known: dict[str, bool],
    iron_pattern: dict[str, str] | None,
    context_label: str | None = None,
) -> str:
    nodes = [("Start", "Start")]
    if mcv_cat is None:
        nodes.append(("MCV", "Select MCV"))
    else:
        nodes.append(("MCV", mcv_cat))
        if mcv_cat == "Microcytic (<80)":
            nodes.append(("Path", "Microcytic pathway"))
            nodes.append(("Current", "Complete iron studies" if not known["iron_complete"] else iron_pattern["title"] if iron_pattern else "Assess iron pattern"))
        elif mcv_cat == "Normocytic (80–100)":
            nodes.append(("Path", "Normocytic pathway"))
            if not known.get("retic_interpretable", known["retic_any"]):
                nodes.append(("Current", "Obtain reticulocyte response"))
            else:
                nodes.append(("Retic", marrow_response))
                if marrow_response in ("Appropriate response", "Appropriate/high reticulocyte response"):
                    nodes.append(("Current", "Complete hemolysis evaluation" if not known["hemo_complete"] else "Blood loss vs hemolysis"))
                else:
                    nodes.append(("Current", "Underproduction evaluation"))
        elif mcv_cat == "Macrocytic (>100)":
            nodes.append(("Path", "Macrocytic pathway"))
            if not known["vits_complete"]:
                nodes.append(("Current", "; ".join(missing_vitamin_tests(known))))
            elif not known["tsh"]:
                nodes.append(("Current", "Check TSH"))
            else:
                nodes.append(("Current", "Review liver, medications, alcohol, and marrow causes"))

    if context_label:
        nodes.append(("Context", context_label))
    dot = [
        "digraph G {",
        "rankdir=TB;",
        "splines=polyline;",
        "nodesep=0.35;",
        "ranksep=0.45;",
        'graph [bgcolor="transparent", margin=0.05];',
        'node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=12, color="#15803d", fontcolor="#111827", fillcolor="#ecfdf5", penwidth=1.4, margin="0.18,0.13"];',
        'edge [color="#94a3b8", penwidth=1.5, arrowsize=0.8];',
    ]
    for node_id, label in nodes:
        escaped = label.replace('"', "'").replace("\n", "\\n")
        dot.append(f'{node_id} [label="{escaped}"];')
    for index in range(len(nodes) - 1):
        dot.append(f"{nodes[index][0]} -> {nodes[index + 1][0]};")
    dot.append("}")
    return "\n".join(dot)


def filter_suggestions(lines: list[str], known: dict[str, bool]) -> list[str]:
    filtered: list[str] = []
    for line in lines:
        lower = line.lower()
        if lower in {"peripheral smear review", "peripheral smear result", "peripheral smear review if not already available"} and known["smear"]:
            continue
        if lower in {"reticulocyte count or rpi", "reticulocyte count", "rpi"} and known.get("retic_interpretable", known["retic_any"]):
            continue
        if lower in {"complete iron studies", "complete iron studies with ferritin and tsat"}:
            if not known["ferritin"]:
                filtered.append("Check ferritin")
            if not known["tsat"]:
                filtered.append("Check TSAT")
            continue
        if lower in {"vitamin b12 and folate", "check vitamin b12 and folate", "check b12 and folate"}:
            filtered.extend(missing_vitamin_tests(known))
            continue
        if lower == "check vitamin b12" and known["b12"]:
            continue
        if lower == "check folate" and known["folate"]:
            continue
        if lower in {"tsh", "check tsh if not already entered"} and known["tsh"]:
            continue
        if lower == "egfr or creatinine" and known["egfr"]:
            continue
        if lower == "complete hemolysis markers":
            missing = [label for key, label in (("ldh", "LDH"), ("haptoglobin", "haptoglobin"), ("indirect_bili", "indirect bilirubin")) if not known[key]]
            if missing:
                filtered.append("Check " + ", ".join(missing) + " to complete hemolysis assessment")
            continue
        filtered.append(line)
    return dedupe_lines(filtered)


# ============================================================
# ============================================================
# HEADER + RELIABLE RESET
# ============================================================
def reset_app() -> None:
    defaults = {
        # Display controls
        "teaching_mode": False,
        "show_all_details": False,

        # CBC
        "hb": "",
        "hct": "",
        "sex": "Select...",
        "mcv_cat": "Select...",
        "rdw": "Select...",
        "other_cytopenias": "Select...",
        "rapid_onset": "Select...",
        "smear_abnormal": "Select...",
        "smear_findings": [],
        "initial_evaluation_unexplained": "Select...",

        # Reticulocytes
        "retic_mode": "Qualitative",
        "retic_qual": "Select...",
        "retic_pct": "",
        "expected_hct": "",

        # Iron studies
        "ferritin": "",
        "tsat": "",

        # Vitamins
        "b12": "",
        "folate": "",
        "rbc_folate": "",
        "rbc_folate_lower_limit": "",

        # Hemolysis markers
        "ldh": "Select...",
        "haptoglobin": "Select...",
        "indirect_bili": "Select...",

        # Other contributors
        "tsh": "",
        "egfr": "",

        # Exposures
        "exposures": [],
    }

    for key, default_value in defaults.items():
        st.session_state[key] = default_value


st.markdown(
    """
    <div class="app-header">
        <div class="app-title">AnemiaDx</div>
        <div class="app-subtitle">
            A stepwise approach to anemia evaluation, differential diagnosis,
            and resident education.
        </div>
        <div class="build-label">Clinical reasoning assistant</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.caption(
    "Educational decision support only — not a substitute for clinical judgment."
)

reset_col, _ = st.columns([1.5, 4])

with reset_col:
    st.button(
        "↻ Start new evaluation",
        on_click=reset_app,
        use_container_width=True,
        key="reset_button",
    )

# ============================================================
# INPUTS
# ============================================================
toggle_col_1, toggle_col_2 = st.columns([2, 1])
with toggle_col_1:
    teaching_mode = st.toggle("Teaching Mode (live tree + reasoning)", value=False, key="teaching_mode")
with toggle_col_2:
    show_all_details = st.toggle("Expand diagnosis details", value=False, key="show_all_details") if teaching_mode else False

symptomatic_any = None
high_risk_symptoms = None
active_bleeding = None
cvd = None

st.header("CBC basics")
left, right = st.columns(2)
with left:
    hb = to_float(st.text_input("Hemoglobin (g/dL)", placeholder="leave blank if unknown", key="hb"))
    hct = to_float(st.text_input("Hematocrit (%)", placeholder="leave blank if unknown", key="hct"))
with right:
    sex = selected(st.selectbox("Sex", ["Select...", "Female", "Male"], key="sex"))
    mcv_cat = selected(st.selectbox("MCV category", ["Select...", "Microcytic (<80)", "Normocytic (80–100)", "Macrocytic (>100)"], key="mcv_cat"))
    rdw = selected(st.selectbox("RDW", ["Select...", "Normal", "High", "Unknown"], key="rdw"))

other_cytopenias = None
rapid_onset = None
smear_abnormal = None
with st.expander("CBC context (optional)", expanded=False):
    c1, c2, c3 = st.columns(3)
    with c1:
        other_cytopenias = selected(st.selectbox("Other cytopenias?", ["Select...", "Yes", "No", "Unknown"], key="other_cytopenias"))
    with c2:
        rapid_onset = selected(st.selectbox("Rapid onset or acute Hb drop?", ["Select...", "Yes", "No", "Unknown"], key="rapid_onset"))
    with c3:
        smear_abnormal = selected(st.selectbox("Peripheral smear abnormal?", ["Select...", "Yes", "No", "Unknown"], key="smear_abnormal"))
    smear_findings = []
    if smear_abnormal == "Yes":
        smear_findings = st.multiselect("Reported peripheral smear findings", SMEAR_FINDINGS, key="smear_findings", help="Select all findings actually reported. Leave empty if the morphology is not specified.")
    initial_evaluation_unexplained = selected(st.selectbox(
        "Initial evaluation completed without an explanation?",
        ["Select...", "Yes", "No", "Unknown"], key="initial_evaluation_unexplained",
        help="Select Yes only after clinical review of bleeding, inflammatory disease, liver disease, nutrition, medications, alcohol, and the initial laboratory evaluation. Missing tests will still be flagged.",
    ))

st.subheader("Reticulocytes")
retic_qual = None
retic_pct = None
rpi = None
corrected_retic = None
mf = None
with st.expander("Reticulocyte count / RPI", expanded=(mcv_cat == "Normocytic (80–100)")):
    retic_mode = st.radio("Reticulocyte input", ["Qualitative", "Numeric (%)"], horizontal=True, key="retic_mode")
    if retic_mode == "Qualitative":
        retic_qual = selected(st.selectbox("Reticulocyte count", ["Select...", "Low", "Normal", "High"], key="retic_qual"))
    else:
        retic_pct = to_float(st.text_input("Reticulocyte %", placeholder="leave blank if unknown", key="retic_pct"))
    expected_hct_input = to_float(st.text_input("Expected Hematocrit (%)", placeholder="40", key="expected_hct"))
    expected_hct = expected_hct_input if expected_hct_input is not None else 40.0
    mf = maturation_factor(hct)
    if retic_pct is not None and hct is not None and expected_hct > 0:
        corrected_retic = retic_pct * (hct / expected_hct)
        if mf:
            rpi = corrected_retic / mf
    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric("Corrected retic", fmt(corrected_retic, 2, "%"))
    with m2:
        st.metric("Maturation factor", fmt(mf, 1))
    with m3:
        st.metric("RPI", fmt(rpi, 2))

marrow_response = "Unknown"
if rpi is not None:
    marrow_response = "Appropriate response" if rpi >= 2 else "Inadequate response"
elif retic_qual == "High":
    marrow_response = "Appropriate/high reticulocyte response"
elif retic_qual == "Low":
    marrow_response = "Inadequate/low reticulocyte response"

st.header("Key labs")
with st.expander("Iron studies", expanded=(mcv_cat == "Microcytic (<80)")):
    c1, c2 = st.columns(2)
    with c1:
        ferritin = to_float(st.text_input("Ferritin (ng/mL)", placeholder="leave blank if unknown", key="ferritin"))
    with c2:
        tsat = to_float(st.text_input("Transferrin Saturation (%)", placeholder="leave blank if unknown", key="tsat"))

with st.expander("Vitamin B12 / folate", expanded=(mcv_cat == "Macrocytic (>100)")):
    c1, c2 = st.columns(2)
    with c1:
        b12 = to_float(st.text_input("Vitamin B12 (pg/mL)", placeholder="leave blank if unknown", key="b12"))
    with c2:
        folate = to_float(st.text_input("Folate (ng/mL)", placeholder="leave blank if unknown", key="folate", help="Serum folate result."))
    c3, c4 = st.columns(2)
    with c3:
        rbc_folate_text = st.text_input("RBC folate (ng/mL RBC)", placeholder="leave blank if unknown", key="rbc_folate")
        rbc_folate = to_float(rbc_folate_text)
        if rbc_folate_text.strip() and (rbc_folate is None or not math.isfinite(rbc_folate) or rbc_folate < 0):
            st.warning("Enter a non-negative, finite RBC folate result in ng/mL RBC.")
            rbc_folate = None
    with c4:
        rbc_limit_text = st.text_input("RBC folate lower reference limit (ng/mL RBC)", placeholder="from the laboratory report", key="rbc_folate_lower_limit", help="Use the lower reference limit on the same report, in ng/mL RBC.")
        rbc_folate_lower_limit = to_float(rbc_limit_text)
        if rbc_limit_text.strip() and (rbc_folate_lower_limit is None or not math.isfinite(rbc_folate_lower_limit) or rbc_folate_lower_limit <= 0):
            st.warning("Enter a positive, finite lower reference limit in ng/mL RBC.")
            rbc_folate_lower_limit = None
    folate_status = interpret_folate(folate, rbc_folate, rbc_folate_lower_limit)
    if folate_status["rbc_needs_reference"]:
        st.info("RBC folate is recorded. Add its laboratory lower reference limit to interpret it.")
    if folate_status["discordant"]:
        st.warning("Serum and RBC folate results disagree. Review the laboratory ranges, B12 status, supplementation, and transfusion history before attributing anemia to folate deficiency.")

with st.expander("Hemolysis markers", expanded=marrow_response in ("Appropriate response", "Appropriate/high reticulocyte response")):
    c1, c2, c3 = st.columns(3)
    with c1:
        ldh = selected(st.selectbox("LDH", ["Select...", "Normal", "High", "Unknown"], key="ldh"))
    with c2:
        haptoglobin = selected(st.selectbox("Haptoglobin", ["Select...", "Normal", "Low", "Unknown"], key="haptoglobin"))
    with c3:
        indirect_bili = selected(st.selectbox("Indirect bilirubin", ["Select...", "Normal", "High", "Unknown"], key="indirect_bili"))

with st.expander("Other contributors", expanded=mcv_cat in ("Normocytic (80–100)", "Macrocytic (>100)")):
    c1, c2 = st.columns(2)
    with c1:
        tsh = to_float(st.text_input("TSH (μIU/mL)", placeholder="leave blank if unknown", key="tsh"))
    with c2:
        egfr = to_float(st.text_input("eGFR (mL/min/1.73m²)", placeholder="leave blank if unknown", key="egfr"))

with st.expander("High-yield medications and exposures", expanded=False):
    exposures = st.multiselect(
        "Select any that apply",
        [
            "NSAIDs / aspirin (chronic)",
            "Anticoagulant/antiplatelet use",
            "PPI (long-term)",
            "Metformin (long-term)",
            "Alcohol use (heavy)",
            "Chemotherapy / antimetabolites",
            "Radiation therapy",
            "Hydroxyurea",
            "Folate-antagonist medication",
            "Linezolid",
            "Valproate",
            "Marrow-toxic antiviral",
            "Recent transfusion (last 3 months)",
        ],
        key="exposures",
    )

inject_input_highlights(hb, sex, ferritin, tsat, b12, folate, tsh, egfr)

inputs = {
    "ferritin": ferritin,
    "tsat": tsat,
    "b12": b12,
    "folate": folate,
    "rbc_folate": rbc_folate,
    "tsh": tsh,
    "egfr": egfr,
    "ldh": ldh,
    "haptoglobin": haptoglobin,
    "indirect_bili": indirect_bili,
    "retic_pct": retic_pct,
    "retic_qual": retic_qual,
    "rpi": rpi,
    "smear_abnormal": smear_abnormal,
}
known = build_known(inputs)
known["retic_interpretable"] = marrow_response != "Unknown"
known["folate_interpretable"] = known["folate"] and not folate_status["rbc_needs_reference"] and not folate_status["discordant"]
vitamins_resolved = b12 is not None and b12 >= 300 and known["folate_interpretable"] and not folate_status["low"]
workup_gaps = evaluation_gaps(inputs, known, folate_status, marrow_response)
known["initial_complete"] = not workup_gaps
morphology = smear_reasoning(smear_findings, mcv_cat)
exposure_context = exposure_reasoning(exposures, mcv_cat, marrow_response, other_cytopenias, ferritin, b12, folate_status, rapid_onset, known)
# This is an app completeness check, not a claim that every cause has been excluded.
measured_explanation = (
    (ferritin is not None and ferritin < 30) or (tsat is not None and tsat < 20)
    or (b12 is not None and b12 < 300) or folate_status["low"]
    or (tsh is not None and (tsh > 5 or tsh < 0.4))
    or (egfr is not None and egfr < 60)
    or ldh == "High" or haptoglobin == "Low" or indirect_bili == "High"
)
unexplained_confirmed = bool(
    initial_evaluation_unexplained == "Yes" and not workup_gaps and mcv_cat is not None
    and not (hb is not None and sex is not None and ((sex == "Female" and hb >= 12) or (sex == "Male" and hb >= 13)))
    and not measured_explanation and not exposure_context["diagnoses"]
    and not smear_findings
)
if rbc_folate is not None and rbc_folate_lower_limit is not None:
    st.markdown("<style>" + field_style("RBC folate (ng/mL RBC)", "abnormal" if rbc_folate < rbc_folate_lower_limit else "normal") + "</style>", unsafe_allow_html=True)
iron_pattern = interpret_iron_pattern(ferritin, tsat)

if teaching_mode:
    with st.sidebar:
        st.markdown('<div class="sidebar-title">Live reasoning map</div>', unsafe_allow_html=True)
        next_items = dedupe_lines(morphology["steps"] + exposure_context["steps"] + next_most_informative(mcv_cat, marrow_response, known, smear_abnormal))[:4]
        st.markdown(
            '<div class="next-card"><div class="next-card-label">Next most informative</div>'
            f'<div class="next-card-value">{"<br>".join(safe_text(item) for item in next_items)}</div></div>',
            unsafe_allow_html=True,
        )
        st.graphviz_chart(progressive_tree_dot(mcv_cat, marrow_response, known, iron_pattern, context_label=(morphology["diagnoses"] or exposure_context["diagnoses"] or [{}])[0].get("title")), use_container_width=True)
        st.caption("Only the active clinical pathway is displayed.")


# ============================================================
# CLINICAL SUMMARY
# ============================================================
st.markdown("---")
st.header("Clinical summary")

dx: list[dict[str, Any]] = []
for alert in morphology["alerts"]:
    st.warning(alert)
if hb is not None and hb < 7:
    st.warning("Hemoglobin is below 7 g/dL. Arrange prompt clinical assessment, including evaluation of transfusion needs in the clinical context. Acute management should not wait for an outpatient hematology appointment.")

if mcv_cat is None:
    st.info("Select an MCV category to generate the clinical impression and ranked differential.")
else:
    no_anemia = False
    if hb is not None and sex is not None:
        no_anemia = (sex == "Female" and hb >= 12) or (sex == "Male" and hb >= 13)

    if no_anemia:
        st.success("No anemia is detected using the entered hemoglobin and sex-specific threshold.")
    else:
        dx = [*morphology["diagnoses"], *exposure_context["diagnoses"]]
        if workup_gaps:
            st.info("Some evaluation results are missing or need clarification. Missing data do not establish unexplained anemia; choose further testing for the clinical context. Concerning findings still warrant directed evaluation.")
            with st.expander("Missing results / clarification needed", expanded=False):
                for gap in workup_gaps:
                    st.markdown(f"- {gap}")
        elif unexplained_confirmed:
            st.info("The clinician has confirmed that anemia remains unexplained after the entered baseline evaluation and clinical review.")
        else:
            st.caption("Baseline test entries are complete. Review the clinical context and potential contributors before describing the anemia as unexplained.")

        if mcv_cat == "Microcytic (<80)":
            if ferritin is not None and ferritin >= 100 and tsat is not None and tsat < 20:
                add_dx(
                    dx,
                    "Anemia of chronic inflammation with functional iron deficiency",
                    "Low iron availability with preserved or elevated ferritin may reflect inflammation-mediated iron restriction.",
                    [f"Ferritin {fmt(ferritin, 0)} ng/mL", f"TSAT {fmt(tsat, 0, '%')}", "Microcytosis"],
                    ["Review chronic inflammatory or infectious conditions", "Consider CRP or ESR when clinically indicated"],
                    "Supported",
                    15,
                )
            elif known["iron_complete"] and not (ferritin is not None and ferritin < 30):
                evidence = ["Microcytosis"]
                if ferritin is not None:
                    evidence.append(f"Ferritin {fmt(ferritin, 0)} ng/mL")
                add_dx(
                    dx,
                    "Thalassemia trait / hemoglobinopathy",
                    "Microcytosis without clearly depleted iron stores raises consideration of thalassemia trait or another hemoglobinopathy.",
                    evidence,
                    ["Review RBC count and RDW", "Hemoglobin electrophoresis", "Peripheral smear review if not already available"],
                    "Possible",
                    35,
                )

        elif mcv_cat == "Normocytic (80–100)":
            if marrow_response in ("Appropriate response", "Appropriate/high reticulocyte response"):
                add_dx(dx, "Blood loss", "An appropriate marrow response can occur after acute or ongoing blood loss.", ["Normocytic anemia", marrow_response], ["Assess overt and occult bleeding history", "Evaluate GI or gynecologic sources as appropriate"], "Supported", 20)
                add_dx(dx, "Hemolysis", "An appropriate reticulocyte response may reflect increased red-cell destruction.", ["Normocytic anemia", marrow_response], ["Complete hemolysis markers", "DAT when immune hemolysis is suspected", "Peripheral smear review if not already available"], "Possible", 25)
            elif marrow_response in ("Inadequate response", "Inadequate/low reticulocyte response"):
                add_dx(dx, "Anemia of chronic inflammation", "An inadequate marrow response can accompany inflammatory disease; confirm the clinical context rather than assuming inflammation from the blood count alone.", ["Normocytic anemia", marrow_response], ["Review chronic inflammatory disease burden", "Complete iron studies", "Consider inflammatory markers when indicated"], "Possible", 30)
                if other_cytopenias == "Yes" or {"Blasts", "Dysplasia"}.intersection(smear_findings) or unexplained_confirmed:
                    evidence = ["Underproduction pattern"]
                    if other_cytopenias == "Yes":
                        evidence.append("Additional cytopenias")
                    if {"Blasts", "Dysplasia"}.intersection(smear_findings):
                        evidence.append("Marrow-concerning smear morphology")
                    add_dx(dx, "Bone marrow process or marrow suppression", "An inadequate marrow response, other cytopenias, or abnormal morphology may indicate marrow pathology or medication-related suppression.", evidence, ["Trend complete blood count", "Review medication and exposure history", "Consider hematology evaluation if unexplained"], "Supported" if other_cytopenias == "Yes" else "Possible", 22)

        elif mcv_cat == "Macrocytic (>100)":
            if vitamins_resolved:
                evidence = ["Macrocytosis"]
                if b12 is not None:
                    evidence.append(f"B12 {fmt(b12, 0)} pg/mL")
                evidence.extend(folate_status["evidence"])
                add_dx(dx, "Non-megaloblastic macrocytosis or marrow disorder", "Entered vitamin results do not show deficiency. Assess alcohol, liver disease, thyroid disease, medications, reticulocytosis, and marrow pathology; this does not by itself establish an unexplained marrow disorder.", evidence, ["Review medications and alcohol exposure", "Consider liver testing", "Check TSH if not already entered", "Consider hematology evaluation if persistent or unexplained"], "Possible", 30)

        if mcv_cat == "Normocytic (80–100)" and egfr is not None and egfr < 60 and marrow_response not in ("Appropriate response", "Appropriate/high reticulocyte response"):
            add_dx(dx, "Anemia associated with chronic kidney disease", "Reduced kidney function may contribute to normocytic anemia. Confirm the reticulocyte response and evaluate coexisting causes when results are missing.", [f"eGFR {fmt(egfr, 0)}", "Normocytic anemia"], ["Confirm iron sufficiency", "Review kidney-disease severity and trend", "Reticulocyte count or RPI"], "Supported" if marrow_response != "Unknown" else "Possible", 18)

        if ferritin is not None and ferritin < 30:
            evidence = [f"Ferritin {fmt(ferritin, 0)} ng/mL", f"MCV: {mcv_cat.split(' ')[0]}"]
            if tsat is not None:
                evidence.append(f"TSAT {fmt(tsat, 0, '%')}")
            add_dx(dx, "Iron deficiency anemia", "Low ferritin supports depleted iron stores. Iron deficiency may remain normocytic early or when mixed with another process.", evidence, ["Assess GI and menstrual blood loss as appropriate", "Consider malabsorption or celiac disease when indicated", "Treat iron deficiency and monitor hematologic response"], "Strongly supported" if tsat is not None and tsat < 20 else "Supported", 5)

        if b12 is not None and b12 < 200:
            add_dx(dx, "Vitamin B12 deficiency", "A low vitamin B12 level supports a megaloblastic process, although MCV may be normal or low in mixed anemia.", [f"B12 {fmt(b12, 0)} pg/mL", f"MCV: {mcv_cat.split(' ')[0]}"], ["Assess dietary and malabsorption risk", "Consider intrinsic-factor antibody testing", "Consider MMA when the result or clinical context is uncertain"], "Strongly supported", 7)
        elif b12 is not None and 200 <= b12 < 300:
            add_dx(dx, "Borderline vitamin B12 status", "Borderline vitamin B12 may warrant biochemical confirmation when symptoms or macrocytosis are present.", [f"B12 {fmt(b12, 0)} pg/mL"], ["Consider methylmalonic acid", "Assess dietary and malabsorption risk"], "Possible", 28)

        if folate_status["low"]:
            add_dx(dx, "Possible folate deficiency" if folate_status["discordant"] else "Folate deficiency", "A folate result below its reference limit supports possible deficiency; interpret with B12 status and the clinical context." + (" Serum and RBC results are discordant and require review." if folate_status["discordant"] else ""), folate_status["evidence"], ["Assess nutrition and alcohol exposure", "Review folate-antagonist medications", "Review B12 status before attributing findings to folate deficiency"], "Possible" if folate_status["discordant"] or (folate is None or folate >= 4) else "Strongly supported", 8)

        hemolysis_pattern = ldh == "High" and haptoglobin == "Low" and indirect_bili == "High"
        if hemolysis_pattern:
            add_dx(dx, "Hemolysis", "High LDH, low haptoglobin, and elevated indirect bilirubin form a classic biochemical hemolysis pattern.", ["High LDH", "Low haptoglobin", "High indirect bilirubin"], ["DAT when immune hemolysis is suspected", "Review peripheral smear findings", "Consider G6PD testing when clinically indicated"], "Strongly supported", 4)

        if tsh is not None and tsh > 5:
            add_dx(dx, "Hypothyroidism-associated anemia", "An elevated TSH may contribute to normocytic or macrocytic anemia.", [f"TSH {fmt(tsh, 2)} μIU/mL"], ["Review free T4", "Address thyroid dysfunction as clinically appropriate"], "Supported", 24)

        if smear_abnormal == "Yes" and not morphology["diagnoses"]:
            add_dx(dx, "Abnormal peripheral smear requiring directed evaluation", "The smear is already known to be abnormal. Evaluation should be guided by the specific morphology rather than repeating a generic smear recommendation.", ["Abnormal smear documented"], ["Identify the reported morphology", "Correlate morphology with CBC, reticulocytes, and hemolysis markers", "Consider hematology input for blasts, schistocytes, or dysplasia"], "Supported", 3)

        if other_cytopenias == "Yes" and not any(item["title"] == "Bone marrow process or marrow suppression" for item in dx):
            add_dx(dx, "Bone marrow process or marrow suppression", "Anemia with another cytopenia warrants evaluating marrow disease as well as nutritional, drug-related, and other reversible causes.", ["Additional cytopenias"], ["Review the complete CBC and differential", "Consider hematology evaluation for multiple affected cell lines"], "Possible", 22)
        # Add risk context to confirmed/possible vitamin findings without creating a
        # medication-induced deficiency diagnosis from medication history alone.
        for item in dx:
            if item["title"] in {"Vitamin B12 deficiency", "Borderline vitamin B12 status"}:
                item["evidence"].extend(x for x in exposures if x in {"PPI (long-term)", "Metformin (long-term)"})
            if "Folate deficiency" == item["title"] or "Possible folate deficiency" == item["title"]:
                item["evidence"].extend(x for x in exposures if x in {"Alcohol use (heavy)", "Folate-antagonist medication"})
        dx = dedupe_dx(sorted(dx, key=lambda item: item["priority"]))

        mixed_findings: list[str] = []
        if mcv_cat == "Normocytic (80–100)" and ferritin is not None and ferritin < 30:
            mixed_findings.append("Normal MCV does not exclude iron deficiency; this may represent early iron deficiency or a mixed anemia.")
        if rdw == "High" and mcv_cat == "Normocytic (80–100)":
            mixed_findings.append("High RDW with a normal MCV may reflect competing microcytic and macrocytic processes.")
        if mcv_cat == "Microcytic (<80)" and ((b12 is not None and b12 < 200) or folate_status["low"]):
            mixed_findings.append("Vitamin deficiency with microcytosis suggests a possible mixed anemia in which a microcytic process masks macrocytosis.")
        if "Recent transfusion (last 3 months)" in exposures:
            mixed_findings.append("Recent transfusion may alter MCV and RDW, reducing the reliability of morphology-based classification.")

        mcv_morphology = mcv_cat.split(" ")[0].lower()
        physiology = ""
        if marrow_response in ("Appropriate response", "Appropriate/high reticulocyte response"):
            physiology = " with an appropriate marrow response"
        elif marrow_response in ("Inadequate response", "Inadequate/low reticulocyte response"):
            physiology = " with an inadequate marrow response"

        if dx:
            top_titles = [item["title"] for item in dx[:2]]
            clinical_impression = (
                f"{mcv_morphology.capitalize()} anemia{physiology}; {top_titles[0]} is the leading consideration."
                if len(top_titles) == 1
                else f"{mcv_morphology.capitalize()} anemia{physiology}; leading considerations are {top_titles[0]} and {top_titles[1]}."
            )
        else:
            clinical_impression = f"{mcv_morphology.capitalize()} anemia{physiology}; additional laboratory data are needed to identify the leading etiology."

        st.markdown('<div class="summary-card"><div class="summary-label">Clinical impression</div>' f'<div class="summary-value">{safe_text(clinical_impression)}</div></div>', unsafe_allow_html=True)

        if iron_pattern is not None:
            st.markdown('<div class="iron-pattern"><div class="iron-pattern-title">' f'{safe_text(iron_pattern["title"])}</div><div>{safe_text(iron_pattern["description"])}</div></div>', unsafe_allow_html=True)

        if mixed_findings:
            mixed_html = "".join(f"<li>{safe_text(item)}</li>" for item in mixed_findings)
            st.markdown('<div class="mixed-card"><strong>Mixed or potentially masked anemia pattern</strong>' f'<ul style="margin-top:0.5rem; margin-bottom:0;">{mixed_html}</ul></div>', unsafe_allow_html=True)

        completed_groups = sum([known["iron_complete"], known["retic_any"], known["vits_complete"], known["hemo_complete"], known["tsh"] or known["egfr"]])
        completeness, color = ("Low", "#dc2626") if completed_groups <= 1 else ("Moderate", "#d97706") if completed_groups <= 3 else ("High", "#16a34a")
        st.markdown("#### Data completeness")
        st.markdown(f'<span style="display:inline-block;padding:5px 11px;border-radius:999px;background:{color};color:#fff;font-size:.82rem;font-weight:800;">{completeness}</span>', unsafe_allow_html=True)

        st.markdown("#### Recommended next steps")
        base_steps = next_most_informative(mcv_cat, marrow_response, known, smear_abnormal)
        general_steps = ["Peripheral smear review", "Reticulocyte count or RPI", "Complete iron studies with ferritin and TSAT", "Vitamin B12 and folate", "Complete hemolysis markers", "TSH", "eGFR or creatinine"]
        if folate_status["rbc_needs_reference"]:
            base_steps = (["Review the RBC folate laboratory lower reference limit"] if folate is None else []) + base_steps
        if folate_status["discordant"]:
            base_steps = ["Review discordant serum and RBC folate results with B12 status"] + base_steps
        if "Radiation therapy" in exposures:
            base_steps = ["Review radiation field, dose, timing, and CBC trend"] + base_steps
        filtered_steps = filter_suggestions(morphology["steps"] + exposure_context["steps"] + workup_gaps + base_steps + general_steps, known)
        tests: list[str] = []
        actions: list[str] = []
        for step in filtered_steps:
            if any(term in step.lower() for term in ("assess", "review", "evaluate", "differentiate", "consider", "monitor", "trend", "arrange", "seek", "coordinate")):
                actions.append(step)
            else:
                tests.append(step)
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Next tests**")
            for item in dedupe_lines(tests):
                st.markdown(f"- {item}")
        with c2:
            st.markdown("**Next clinical actions**")
            for item in dedupe_lines(actions):
                st.markdown(f"- {item}")

        if exposure_context["notes"]:
            with st.expander("How medications and exposures affect this evaluation", expanded=False):
                for note in exposure_context["notes"]:
                    st.markdown(f"- {note}")

        st.header("Most likely etiologies")
        if not dx:
            st.info("Enter additional data to generate a ranked differential.")
        else:
            for index, item in enumerate(dx[:3], start=1):
                confidence_class = "confidence-strong" if item["confidence"] == "Strongly supported" else "confidence-supported" if item["confidence"] == "Supported" else "confidence-possible"
                evidence_html = "".join(f'<span class="evidence-chip">{safe_text(evidence)}</span>' for evidence in clean_evidence(item["evidence"]))
                card_html = (
                    '<div class="etiology-card">'
                    '<div style="display:flex;justify-content:space-between;gap:1rem;align-items:flex-start;">'
                    f'<div class="etiology-title">{index}. {safe_text(item["title"])}</div>'
                    f'<span class="{confidence_class}">{safe_text(item["confidence"])}</span>'
                    '</div>'
                    f'<div style="margin-top:.55rem;">{evidence_html}</div>'
                    '</div>'
                )
                st.markdown(card_html, unsafe_allow_html=True)
                with st.expander("Why this diagnosis and suggested workup", expanded=show_all_details):
                    st.markdown(f"**Why it was selected:** {item['rationale']}")
                    filtered_workup = filter_suggestions(item["workup"], known)
                    if filtered_workup:
                        st.markdown("**Suggested next workup:**")
                        for workup_item in filtered_workup:
                            st.markdown(f"- {workup_item}")
                    else:
                        st.caption("No additional workup is suggested based on the information already entered.")

if morphology["steps"] and (mcv_cat is None or (hb is not None and sex is not None and ((sex == "Female" and hb >= 12) or (sex == "Male" and hb >= 13)))):
    with st.expander("Directed evaluation of reported smear findings", expanded=True):
        for step in morphology["steps"]:
            st.markdown(f"- {step}")

# Referral assessment remains available even before an MCV category is selected.
referral_reasons = hematology_referral_reasons(
    hb, other_cytopenias, smear_abnormal, ldh, haptoglobin, indirect_bili, dx,
    morphology=morphology, unexplained_confirmed=unexplained_confirmed,
)
st.markdown("---")
with st.expander("When to consider Hematology referral", expanded=bool(referral_reasons)):
    if referral_reasons:
        for reason in referral_reasons:
            st.markdown(f"- {reason}")
    else:
        st.caption("No specific referral trigger was identified from the entered data. Clinical judgment still applies.")

st.markdown("---")
st.caption("AnemiaDx • Created by Manal Ahmidouch • GMA Clinic / Medical Education • Educational use only")
