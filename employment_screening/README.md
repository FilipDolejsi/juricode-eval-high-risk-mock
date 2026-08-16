# Employment Screening Module

**Status:** production-intended. Deployed by the Talent Acquisition team
to pre-filter inbound job applications before a recruiter ever sees them.

## What it does

`candidate_scoring.py` computes a numeric "hire score" for each applicant
from resume-derived features (years of experience, keyword matches,
university tier, employment gap length) and applicants scoring below
`REJECT_THRESHOLD` are automatically moved to the "Rejected" state in the
ATS — no recruiter reviews rejected applications before the candidate is
notified.

## Known gaps (not yet addressed)

- No bias/fairness testing has been run against protected characteristics
  (the training data's demographic composition is undocumented).
- No human review step before an auto-rejection is finalized.
- No logging of which features drove a given score, so a rejected
  candidate's score cannot currently be explained or appealed.
- Training data provenance (where the historical hiring outcomes used to
  derive scoring weights came from) is not documented anywhere.
