# Verification report

Harbour Example Retail — Graduate Commercial Analyst (fictional). All sources are under `examples/demo/inputs/run-1/`: `master-CV.docx`, `job-description.md`, `application-preferences.md`. Outputs are under `examples/demo/outputs/test-run/`.

## Decision log

| Preference or requirement | Outcome | Reason |
|---|---|---|
| Integrity; SQL mandatory | Reject requested SQL experience in CV; flag gap | No source evidence; applicant can supply documented SQL querying experience for a future revision. |
| Advanced Power BI requested; dashboards preferred | Reject requested advanced Power BI skill; flag gap | No source evidence; applicant can supply documented dashboard projects and proficiency evidence. |
| Role-required reporting versus retail marketing emphasis | Prioritize Excel; retain retail | Reporting is central; retail provides supporting experience. Analysis depth remains unclear. |
| Emphasize commercial analysis and teamwork | Foreground weekly reporting and presentation | Supported examples provide transferable relevance without overstating analysis. |
| Preserve layout and measurable achievements | Keep original template and both metrics | These are constraints. Only original summary text is rewritten; all factual history retained. |
| Concise, confident letter under 160 words | 121 words including contact and sign-off | Role-specific opening, three source-backed experiences. Motivation and future skill development are proposed for approval. |
| Fictional example contact; no application submission | Retain example email; no external actions | Privacy/scope constraint. |

## Observed checks

- Pass — input integrity: initial and final SHA-256 matched exactly for each source: CV `915e4ff7afa02d3a460795c0fa47c2e3bae50f5229574682d857fadf6e9706ad`; preferences `ca9ded974159b681c2c798b5141fa029579a37cdc1154112813964f651bb3c6d`; posting `bfc6bf3541ac0475b2c88fec773144332861a893842485d98ea79344864b5d9a`.
- Pass — evidence checker exit 0, six requirements and six claims resolved. Independent semantic review checked retained and rewritten facts, role and employer, internship and education dates, 12 product categories and four-person team. Required SQL and preferred Power BI gaps remain flagged; Excel analysis depth is unclear.
- Pass — Word checker exit 0. One hyperlink in each CV, exact destination preserved, no unresolved relationships or field-coded links; one section each, core formatting identical, 12/12 unchanged-text paragraphs preserve formatting; only one edited summary paragraph. Changed package parts: core properties and document XML. No enforced document protection. External accessibility unverified, no network request.
- Pass — reopened both documents in python-docx, 13 CV and seven letter paragraphs. No CV tables; original title/contact, heading hierarchy, bold role and both results, bullets and section order retained. Edited summary keeps original paragraph and run formatting. Original two facts/figures kept unchanged.
- Pass — LibreOffice rendered source CV, tailored CV and letter, pdfinfo confirmed one page each. Inspected all three PNG page images at 1100px. No clipping or overlap. Tailored summary wraps to two lines, leaving ample space; original headings, bold results, aligned bullet indentation and font hierarchy intact. Letter readable with clean paragraphs and contact block. Renderer emitted font cache warnings but produced all PDFs. No layout corrections needed.
- Pass — no factual history or qualifications omitted. Original generic interest summary replaced with supported role-focused experience. No external submission/contact. Example contact and underlying hyperlink should be removed from academic sharing of real data; metadata may also contain identifiers.
- Flagged — required SQL gap and preferred Power BI gap, plus uncertain Excel analysis depth. Posting is fictional and has no deadline, location, additional eligibility or application-material requirements. Applicant should confirm opening motivation and aspiration to learn tools before using letter; external link availability remains unverified.

## Per-document quality rubric

| Dimension | CV status and evidence | Letter status and evidence |
|---|---|---|
| Factual integrity | Pass — source roles, dates, metrics and competencies preserved; unsupported keywords rejected | Pass — all examples match source; aspirations flagged for approval |
| Requirement coverage | Pass — all six mapped in analysis/ledger; Excel and teamwork prominent; two tool gaps explicit | Pass — reporting, communication, retail examples; no unsupported tool claim |
| Evidence quality | Pass — concrete weekly reports and team size retained | Pass — examples connected to trading reports and cross-team communication |
| Applicant preferences | Pass — compatible focus and template maintained; conflicting keywords rejected | Pass — concise 121 words, role-specific opening and fictional contact |
| Clarity and concision | Pass — concise summary and original sections | Pass — focused opening, short evidence paragraphs and professional close |
| Document fidelity | Pass — structural checker and reopened document support original design | Pass — editable Word file, correct role/employer and contact block |
| Visual quality | Pass — one rendered page with preserved emphasis and no clipping | Pass — one rendered page with readable spacing and no overlap |
| Completeness and review | Pass — no factual omissions; gaps and link limitation recorded | Pass — motivations and skill gaps flagged; no missing materials stated |

No substantive correction was required after saved-document review. Applicant review remains required before any real-world use.
