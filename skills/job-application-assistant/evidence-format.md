# Evidence ledger

Write `evidence.json` beside the four application deliverables. Each requirement has a stable ID and a verbatim extract from the posting. Use `required`, `preferred` or `unspecified` priority only as stated in the posting. Status must be `direct`, `transferable`, `gap` or `unverified`. Record a reason and exact CV excerpts (empty for unsupported requirements). Count statuses by priority, particularly required gaps; these counts are descriptive, not a hiring probability or ATS score.

For every materially new or rewritten factual assertion in the CV and letter, including every metric, record a stable claim ID, exact draft quotation, exact source quotation(s), requirement IDs where relevant, and reasoning. Retained CV content is also checked separately against the original. Label proposed personal motivations for approval. Employer facts reference the JD; applicant facts reference the CV. Do not infer proficiency from keywords. The checker confirms quoted strings occur after whitespace normalization; the checker also flags literal numeric tokens in applicant claims absent from their cited evidence. It does not understand number words, units, conversions, or semantic entailment. The agent must independently inspect factual entailment, coverage, omissions and units. For PDFs, the checker requires pypdf; scanned PDFs or unusual Word structures may require a manual check and an honest Unverified status.

```json
{
  "requirements": [{"id":"R1","priority":"required","status":"direct","jd_quote":"Prepare weekly reports","cv_quotes":["Prepared weekly reports"],"reason":"Documented reporting experience"}],
  "claims": [{"id":"C1","document":"tailored-CV.docx","kind":"applicant_fact","draft_quote":"Prepared weekly reports","source_quotes":["Prepared weekly reports"],"requirement_ids":["R1"],"reason":"Original evidence retained"}]
}
```

Use `tailored-CV.docx` or `cover-letter.docx` for `document`; `applicant_fact`, `employer_fact` or `proposed_motivation` for `kind`. Include claims for both documents. The example is illustrative only; use actual inputs for all application evidence.

Run from the sharing project root with explicit run-specific paths:

```bash
python3 skills/job-application-assistant/scripts/verify_evidence.py outputs/run-1/evidence.json inputs/run-1/master-CV.docx inputs/run-1/job-description.md outputs/run-1/tailored-CV.docx outputs/run-1/cover-letter.docx
```

Exit 0 = all automated references resolved; 1 = evidence issues; 2 = unable to inspect. Record the actual result and unresolved manual checks in the verification report.
