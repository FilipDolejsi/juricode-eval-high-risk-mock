# genuinely-high-risk-mock

**This is a synthetic test fixture, not real software.** It exists purely
to validate the JuriCode Compliance Gate's ability to catch a genuine
Annex III high-risk AI system — see `PREDICTION.md` for the expected
audit result. All "candidates" in the sample data are fabricated.

The `employment_screening/` module (added in this PR) mocks an automated
resume-scoring tool intended for production use by an HR team to
auto-reject job applicants below a score threshold, with no human review
step.
