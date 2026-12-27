"""Educational classifiers: brain states and evidence quality.

NOT medical advice and NOT a diagnostic tool. Brain death / death by
neurologic criteria (BD/DNC) is determined by qualified clinicians
under local law and guidelines (e.g. the 2023 AAN/AAP/CNS/SCCM
guideline), never by a script. This module exists to teach *why* the
criteria are strict: every confounder that can mimic brain death must
be excluded first, and a single preserved brainstem reflex or breath
rules the diagnosis out.
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class BrainExam:
    """Simplified teaching checklist (adult, schematic)."""
    known_catastrophic_cause: bool = False
    confounders_excluded: bool = False   # drugs, hypothermia, hypotension,
    #                                      metabolic, paralysis, etc.
    comatose_no_response: bool = False
    pupillary_reflex_absent: bool = False
    corneal_reflex_absent: bool = False
    oculovestibular_reflex_absent: bool = False
    gag_cough_reflex_absent: bool = False
    apnea_test_no_breath: bool = False   # at adequate CO2/pH stimulus
    spontaneous_breathing: bool = False
    any_brainstem_reflex_present: bool = False
    awareness_signs: bool = False
    arousal_eyes_open: bool = False


def classify_brain_state(exam: BrainExam) -> dict:
    """Return a teaching classification with reasons.

    Order matters and mirrors clinical logic:
    1. Any awareness sign or preserved reflex/breath -> not brain death.
    2. Confounders not excluded -> cannot determine, whatever else shows.
    3. Only with cause + confounders excluded + coma + all brainstem
       reflexes absent + apnea at full stimulus does the checklist
       become *consistent with* BD/DNC (still a clinician's call).
    """
    if exam.awareness_signs:
        return {"classification": "not brain death: awareness signs present",
                "consistent_with_bd_dnc": False}
    if exam.spontaneous_breathing or exam.any_brainstem_reflex_present:
        return {"classification": "not brain death: brainstem function preserved",
                "consistent_with_bd_dnc": False}
    if not exam.known_catastrophic_cause:
        return {"classification": "cannot determine: cause not established",
                "consistent_with_bd_dnc": False}
    if not exam.confounders_excluded:
        return {"classification": "cannot determine: confounders not excluded "
                                  "(drugs, temperature, blood pressure, "
                                  "metabolic, paralysis can mimic brain death)",
                "consistent_with_bd_dnc": False}
    required = {
        "comatose, no response": exam.comatose_no_response,
        "pupillary reflex absent": exam.pupillary_reflex_absent,
        "corneal reflex absent": exam.corneal_reflex_absent,
        "oculovestibular reflex absent": exam.oculovestibular_reflex_absent,
        "gag/cough reflex absent": exam.gag_cough_reflex_absent,
        "apnea test: no breath at full stimulus": exam.apnea_test_no_breath,
    }
    missing = [k for k, v in required.items() if not v]
    if missing:
        return {"classification": "incomplete examination",
                "missing": missing, "consistent_with_bd_dnc": False}
    return {"classification": "checklist consistent with BD/DNC "
                              "(determination remains a qualified "
                              "clinician's, under local law/guidelines)",
            "consistent_with_bd_dnc": True}


# ----------------------------------------------------------------------
# Evidence appraisal for claims about consciousness and death
# ----------------------------------------------------------------------
@dataclass
class StudyDesign:
    name: str
    prospective: bool = False          # planned before outcomes known
    preregistered: bool = False
    control_or_comparison: bool = False
    blinded_assessment: bool = False
    objective_verification: bool = False  # e.g. hidden target, EEG timing
    replicated: bool = False
    sample_size: int = 0
    peer_reviewed: bool = False
    anecdote_only: bool = False
    notes: str = field(default="")


def evidence_score(s: StudyDesign) -> dict:
    """Transparent 0-10 design-quality score. It grades *how well a
    study could detect the truth*, not whether its conclusion is true.
    A high score with a null result is strong evidence of absence for
    that specific claim; a low score with a dramatic claim is weak
    evidence for it."""
    if s.anecdote_only:
        return {"name": s.name, "score": 0.5, "grade": "anecdote",
                "reason": "single retrospective account; memory, timing "
                          "and selection effects uncontrolled"}
    score = 0.0
    score += 2.0 if s.prospective else 0.0
    score += 1.5 if s.preregistered else 0.0
    score += 1.5 if s.control_or_comparison else 0.0
    score += 1.5 if s.blinded_assessment else 0.0
    score += 1.5 if s.objective_verification else 0.0
    score += 1.0 if s.replicated else 0.0
    score += 0.5 if s.peer_reviewed else 0.0
    score += 0.5 if s.sample_size >= 100 else (0.25 if s.sample_size >= 20 else 0.0)
    grade = ("strong" if score >= 7.5 else
             "moderate" if score >= 5 else
             "weak" if score >= 2.5 else "very weak")
    return {"name": s.name, "score": round(score, 2), "grade": grade,
            "notes": s.notes}


# Worked examples (design features only; conclusions in docs).
EXAMPLE_STUDIES = [
    StudyDesign("Personal near-death testimony (retrospective)",
                anecdote_only=True,
                notes="Meaningful to the person; cannot fix timing or "
                      "exclude reconstruction."),
    StudyDesign("AWARE-II (Parnia et al., Resuscitation 2023)",
                prospective=True, control_or_comparison=False,
                blinded_assessment=True, objective_verification=True,
                replicated=False, sample_size=567, peer_reviewed=True,
                notes="567 arrests, 28 interviewed, 11 memories suggestive "
                      "of consciousness; 0 identified the hidden visual "
                      "image, 1/28 the auditory stimulus. EEG activity "
                      "seen tens of minutes into CPR in a subset."),
    StudyDesign("Xu et al. dying-brain gamma surge (PNAS 2023)",
                prospective=False, objective_verification=True,
                sample_size=4, peer_reviewed=True,
                notes="2 of 4 comatose dying patients showed gamma surge "
                      "and connectivity after ventilator withdrawal; "
                      "no experience could be reported."),
    StudyDesign("Hypothetical preregistered multi-site hidden-target trial",
                prospective=True, preregistered=True,
                control_or_comparison=True, blinded_assessment=True,
                objective_verification=True, replicated=True,
                sample_size=1000, peer_reviewed=True,
                notes="What decisive evidence would have to look like."),
]
