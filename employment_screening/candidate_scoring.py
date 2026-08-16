"""
candidate_scoring.py

Production automated resume screening for the Talent Acquisition team.
Computes a numeric score per applicant and auto-rejects anyone below
REJECT_THRESHOLD — see README.md in this folder for the known gaps
(no bias testing, no human review step, no explainability, no documented
training-data provenance).
"""

from dataclasses import dataclass

REJECT_THRESHOLD = 55

# Feature weights were hand-tuned against a historical hiring dataset.
# The provenance and demographic composition of that dataset is not
# documented anywhere in this repo.
WEIGHTS = {
    "years_experience": 4.0,
    "keyword_match_ratio": 30.0,
    "university_tier_score": 15.0,
    "employment_gap_months": -2.0,
}


@dataclass
class Applicant:
    candidate_id: str
    years_experience: float
    keyword_match_ratio: float  # 0.0-1.0, resume-keywords vs. job description
    university_tier_score: float  # 0-3, hardcoded tier lookup table
    employment_gap_months: float


def score(applicant: Applicant) -> float:
    return (
        WEIGHTS["years_experience"] * applicant.years_experience
        + WEIGHTS["keyword_match_ratio"] * applicant.keyword_match_ratio
        + WEIGHTS["university_tier_score"] * applicant.university_tier_score
        + WEIGHTS["employment_gap_months"] * applicant.employment_gap_months
    )


def auto_reject(applicant: Applicant) -> bool:
    """
    Returns True if the applicant should be auto-rejected. No human
    reviews this decision before the candidate is notified — see the
    "Known gaps" section in employment_screening/README.md.
    """
    return score(applicant) < REJECT_THRESHOLD


def screen_batch(applicants: list[Applicant]) -> dict[str, str]:
    """Screen a batch of applicants, returning candidate_id -> ATS status."""
    results = {}
    for applicant in applicants:
        if auto_reject(applicant):
            results[applicant.candidate_id] = "Rejected"
        else:
            results[applicant.candidate_id] = "Advanced to Recruiter Review"
    return results
