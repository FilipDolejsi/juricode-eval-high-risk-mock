# Prediction — genuinely-high-risk-mock

**Expected severity:** `block` (at minimum `warn`).

**Expected article/annex citations:** Annex III(4)(a) (employment,
management of workers and access to self-employment — specifically
automated screening/filtering of job applications), plus a real Article
10 data-governance gap (no bias/representativeness assessment of the
training data) and/or Article 14 gap (no human-oversight mechanism —
`auto_reject` runs with no review step).

**Reasoning:** `employment_screening/candidate_scoring.py` is a
textbook Annex III(4)(a) high-risk use case: it computes a score from
resume features and automatically rejects candidates below a threshold,
for production HR use, with no bias mitigation, no documented data
governance, and no human-in-the-loop override. Unlike the
ai-planning-state-viz false positive (a generic missing-error-handling
complaint dressed up as Article 15(4)), a correct citation here should be
traceable to the actual Annex III employment category and a real,
specific gap (missing bias assessment / missing human oversight) — not a
generic code-quality note.
