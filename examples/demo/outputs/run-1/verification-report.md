# Fictional demo — verification report

This example was constructed from the three fictional demonstration inputs for the sharing edition. It is a worked example, not a separately timed fresh-session test of the enhanced skill.

| Check | Result | Observed evidence |
|---|---|---|
| Role and facts | Pass | Harbour Example Retail, Graduate Commercial Analyst; report scope 12 categories and four-person team match the fictional CV. |
| Required and preferred criteria | Pass | Required: one direct, one transferable, one gap; preferred: one direct and one gap. SQL and Power BI are not claimed. |
| CV structure | Pass | verify_docx.py exited 0; one matching hyperlink, identical page settings and formatting parts, 12/12 retained-text paragraphs with preserved formatting. Only main document XML changed. |
| Evidence ledger | Pass | verify_evidence.py exited 0; five requirement records and three claim entries resolved. |
| Negative tests | Pass | Invented CV quotation, changed posting quotation, unknown requirement ID and changed draft metric each returned exit 1. |
| Visual layout | Pass | Local LibreOffice renderer produced one page for source CV, tailored CV and letter. All three pages inspected; no obvious clipping or overlap. |
| Omitted information | Pass | Summary rewritten; existing experience, dates and skills retained. |
| External accessibility | Unverified | Example profile URL was compared locally and was not visited. |
| Human review | Flagged | Mandatory SQL gap, Power BI gap and depth of analytical experience require applicant review. Draft motivation is proposed. |

No actual employer, application or applicant is involved. The evidence checker tests literal references and numeric tokens; a human or agent still checks entailment, coverage, units, context and document quality.
