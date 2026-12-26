---
name: job-application-assistant
description: A reusable workflow for analyzing job requirements, matching them against a master CV, generating tailored application documents and verifying accuracy and formatting.
---

## Inputs

Designed for graduates and early-career applicants. For each authorized application run, use the project workspace and the user-specified run identifier. Resolve paths from the workspace root, with the following folder convention. Replace `N` with the authorized run number and use the actual filenames found in that folder.

| Required input | Location | Authority |
|---|---|---|
| Master CV in editable Word (.docx) format | `inputs/run-N/master-CV.docx` or the identified master CV in the run folder | Applicant's documented employment history, dates, qualifications, skills, contact details and achievements. Also the original Word template. |
| Job description (PDF, Word or text) | The identified job description in `inputs/run-N/` | Employer, job title, responsibilities, eligibility, required/preferred skills and application instructions. |
| Application preferences (Markdown or other readable text) | `inputs/run-N/application-preferences.md` or the identified preferences file | Writing style, emphasis, sections to retain, and positioning preferences. |

The corresponding output folder is `outputs/run-N/`. If the user explicitly specifies another input/output pair (including the fictional demo), use those folders within the sharing workspace. Follow applicable project instructions (such as `AGENTS.md` if present). Use only the selected run's supplied sources and this skill. Ask the user to identify the intended run or input when multiple possibilities exist or required files are missing. Do not infer a missing job description or CV from another run.

Do not assume an applicant's industry, degree, experience level, technical skills, or employer. Derive these from the current inputs. Distinguish source-supported facts, applicant preferences, reasonable inferences, and missing/conflicting/unverified information. Source-supported facts are checked against the supplied files; their real-world authenticity may still be unverified.

## Decision hierarchy and quality standards

Read [quality-rubric.md](quality-rubric.md) before analyzing the posting. Apply the decision priorities and review criteria in every run. Treat the master CV as evidence, mandatory and preferred requirements as relevance criteria, and preferences as compatible constraints, positioning priorities or style choices. Record material conflicts, rejected unsupported claims and reasons. Do not infer skills from preferences.

## Steps

### 1. Inspect and validate inputs

- Identify and record the actual input paths and target output folder. Verify the inputs exist, are readable, and correspond to the authorized run. Extract text from all relevant pages and inspect tables, headers, footers and hyperlinks where applicable. If a PDF is scanned, use available local OCR or visual inspection, flag uncertain extraction, and request clarification of material missing content.
- Review the CV's content and Word structure, including original page settings, section order, fonts, heading styles, direct formatting, lists, tables, aligned locations, and emphasis on achievements. Inventory actual hyperlink relationships and destination addresses, rather than relying on visible link text. Record source file fingerprints (SHA-256 or equivalent) before editing.
- Classify applicant preferences and identify conflicts using [quality-rubric.md](quality-rubric.md). Ask for clarification if there is a material contradiction or essential input needed to complete a faithful draft. When a preference requests an undocumented qualification, flag it, exclude it from claims and continue with supported evidence.

### 2. Extract the requirements

- Identify the employer, exact job title, location (if specified), responsibilities, eligibility conditions, required and preferred competencies, and application instructions. Capture specific source locations (page, section or paragraph).
- Distinguish mandatory from preferred requirements when the posting does so. Flag ambiguous or missing requirements and any unavailable supporting documents. Do not infer an employer's current circumstances or role availability beyond the supplied posting.

### 3. Map requirements to applicant evidence

- Create `job-fit-analysis.md` with the confirmed employer and role, a qualitative overall fit assessment, a requirement-by-requirement evidence table, skill gaps, application positioning and open questions.
- For each significant requirement, cite the matching CV section, role, skill or achievement and assign a supported match, transferable/partial match, gap or unverified status. Explain the reasoning. Do not treat a listed tool as evidence of a completed project, proficiency level or employment experience unless the CV establishes that claim.
- For numerical or date-based eligibility criteria, calculate only from documented dates, make assumptions explicit, and identify ambiguity such as overlapping roles, incomplete date precision or unspecified treatment of internships. Avoid fabricated fit scores.
- Identify the most relevant achievements and experiences to emphasize. Apply the decision hierarchy and record why selected evidence was prioritized over alternatives. Note material skills or qualifications that have no documented evidence. Keep the application preferences separate from factual qualifications.

- Create `evidence.json` following [evidence-format.md](evidence-format.md). Report separate counts for required, preferred and unspecified requirements by evidence status; flag mandatory gaps or unclear eligibility before tailoring. Never convert this into a predicted hiring probability or claimed ATS score.
- Run a screening review: identify posting terminology honestly supported by the source, relevant evidence to foreground, missing keywords that must not be added, and questions a recruiter might reasonably ask. Flag complex CV tables, graphics or unusual text order for human review; do not promise ATS compatibility.

### 4. Tailor the original Word CV template

- Work from a copy of the source `.docx`; save it as `tailored-CV.docx` in the authorized output folder. Do not rebuild the CV from a generic template. Use a Word-aware editor (for example, python-docx) or targeted OOXML package editing that preserves existing format and relationships. If necessary, inspect `word/document.xml`, styles, numbering, theme, relationships and related content parts in the DOCX ZIP package.
- Retain the original page size and margins, heading and contact layout, section hierarchy, fonts, spacing, alignment/tabs, bullet and table structures, job locations and direct bold/italic highlighting. Preserve intact hyperlink nodes and their relationships. When editing mixed-format paragraphs, change the relevant text runs or XML text nodes while keeping their paragraph/run properties; assigning whole paragraph text can erase formatting and links. Move intact bullet paragraphs to emphasize relevant evidence where useful. Preserve unaffected package parts.
- Tailor the professional summary, bullet order, and wording to the requirements using the applicant's documented qualifications and preferences. Retain accurate employer names, role titles, employment dates, qualifications and numerical achievements. Maintain relevant industry experience and supported skills. Keep education and other information in the sections specified by the applicant; apply personal preferences only when supplied by this applicant.
- Prioritize achievements, quantify them only when supported, and maintain the original meaning and units. If space or relevance calls for omitting content, record what was omitted and why in the verification report. Do not obscure material employment history or remove relevant qualifications simply to fit a page.
- Keep the original visual design. Shorten wording or reuse an existing formatting pattern when necessary rather than arbitrarily redesigning the CV or shrinking text. If fidelity cannot be maintained with an available editor, report the issue and ask for clarification or manual help.

### 5. Write the cover letter

- Create an editable `cover-letter.docx` addressed to the confirmed company and role. Use professional, concise, natural English and follow supplied applicant preferences.
- Open with a role-specific motivation grounded in the posting, connect two or three relevant source-supported achievements to the employer's stated needs, then conclude with the applicant's interest. Treat proposed motivation and future aspirations as draft positioning for the applicant's review. Avoid unsupported employer facts, generic praise, exaggerated claims, invented experience and guessed recipient names or addresses.
- Retain appropriate applicant contact details from the source and handle personal information according to the user's preferences and the privacy boundaries below.

### 6. Self-review, verify and correct recoverable problems

- Follow the self-review procedure and complete the per-document table in [quality-rubric.md](quality-rubric.md). Record each dimension with observed evidence, status and unresolved conditions. Compare against the original inputs and apply the decision hierarchy, rather than judging the quality of prose alone.

- Reopen the saved CV and cover letter with an available Word-aware tool to confirm valid editable Word structure. Check factual and numerical claims across all deliverables against the authoritative inputs, retaining an evidence trail in the verification report. Confirm dates, job titles, qualifications, skills, numerical values and units. Verify the requirements mapping and limitations.
- Compare the original and tailored Word documents structurally, including actual hyperlink counts and destinations, section/page settings, preserved formatting parts and formatting of retained text. Run the included read-only checker as described under **Checks**. Review its findings and manually compare formatting for edited paragraphs, job headings and alignment that the checker cannot conclusively evaluate. Correct unexpected differences, then rerun the checks on the final saved documents.
- Render the master CV, tailored CV and cover letter using an available DOCX renderer (such as Word's PDF export or headless LibreOffice with an isolated writable profile inside the workspace). Determine actual page counts from rendered output and inspect every page for alignment, retained emphasis and layout, readability, wrapping, clipping, overlap and unexpected pagination. Compare the source and tailored CV visually. Correct layout problems and rerender. Page counts need not be identical if the change is justified and template fidelity is maintained.
- If rendering fails, try a permitted recovery such as a fresh local rendering profile. If unavailable or unsuccessful, explicitly mark visual layout and page counts **Unverified**, state the actual failure and request human inspection. Record any later human review separately, with its reported evidence. Do not report a visual pass from XML inspection or stale page-count metadata alone.
- Compare original input fingerprints with the baseline. Check outputs are confined to the correct run folder. Record the outcome, method, evidence, omissions, corrections and limitations of each check in `verification-report.md`. Complete the factual, structural and visual checks to the extent supported by available tools and evidence.

- Before reporting, verify the evidence ledger with the command in [evidence-format.md](evidence-format.md), using the actual paths. Resolve failures or record why a check remains unverified; separately review whether the evidence supports the meaning and whether all materially edited facts are represented. Review each posting instruction including deadline, eligibility and requested supporting materials.

### 7. Save and present the application package

Save the final versions under the authorized output folder and confirm their presence and readability.

```text
outputs/run-N/
├── job-fit-analysis.md
├── tailored-CV.docx
├── cover-letter.docx
├── evidence.json
└── verification-report.md
```

The verification report should identify the target employer and role, actual input paths, the checks and their evidence/status, intentionally omitted CV content with reasons, material preference conflicts, the per-document quality rubric, corrections and remaining issues. Report the link-preservation and external-validity checks separately. Keep temporary rendering artifacts and test files inside the workspace; remove temporary artifacts created for the run after verification. Present the five files, a concise job-fit summary, verification results and any unresolved issues in beginner-friendly language. Stop after the requested run and await the applicant's review.

## Checks

Use **Pass** for observed evidence meeting a check, **Fail** for an observed mismatch, **Flagged** for a source issue, eligibility uncertainty or required clarification, and **Unverified** when available evidence or tools cannot establish a result. Record the method and finding for every check. Preserve prior failed checks and subsequent corrections where a rerun is needed.

| Check | Measurable acceptance criteria |
|---|---|
| Input identity and integrity | Actual input paths and correct run are recorded; before/after SHA-256 fingerprints of all three source files match. |
| Requirements and fit | Each material job requirement is mapped to specific source evidence, a partial match, a gap or an unverified status. Company and role match the supplied posting. |
| Factual accuracy | Each material claim in the analysis, CV and letter is traceable to the supplied source. No unsupported factual assertions or fabricated skills, experiences, qualifications or achievements appear. Inferences and preferences are identified appropriately. |
| Employment dates and qualifications | All retained employer/role/date, credential and academic details match the source exactly in substance. Any ambiguity is flagged rather than guessed. |
| Numerical achievements | Every metric and unit matches the source, including counts, percentages, currencies and magnitude. Derived estimates show their calculation and assumptions. |
| Template and formatting preservation | Compare original and final page size/margins, fonts, heading styles/section order, paragraph/list formatting, location alignment, and bold/italic emphasis. All applicable original design elements are preserved unless a justified change was authorized. Inspect edited paragraphs manually. |
| Hyperlink preservation | Compare the count and actual target (and internal anchor where applicable) of every original hyperlink with the final CV, including relationship-backed links. No lost or changed destinations; unresolved relationships are flagged. External accessibility remains unverified unless separately tested with authorization. |
| Word structure and editability | Both DOCX files are readable, valid packages with editable document content and no newly introduced editing restriction. Reopen using a Word-aware tool. |
| Page counts | Record actual rendered page counts for the original CV, tailored CV and cover letter. Explain any differences from the source or intended layout. |
| Visual layout | Inspect every rendered page, with zero obvious clipping/overlap or unintended layout and alignment changes. Verify original highlights and locations in the tailored CV. If inspection is unavailable, mark Unverified and request manual review. |
| Omitted content | Every intentional omission is listed with its specific reason; no relevant factual claim is misleading due to an omission. |
| Applicant preferences and cover letter | Positioning and section preferences are followed; letter identifies the employer and role and includes specific, source-supported relevant examples. |
| Missing information and privacy | All important unsupported requirements, unclear dates, missing documents and other verification limitations are flagged. Identify personal information that should be redacted in academic or shared copies, including underlying links. |
| Output and scope | All five files are in the authorized run folder; original inputs and unrelated files are preserved; no external application actions occurred. |

### Lightweight Word structure checker

Run the included [scripts/verify_docx.py](scripts/verify_docx.py) from the workspace root, replacing the illustrative paths with the actual paths recorded in Step 1.

```bash
python3 skills/job-application-assistant/scripts/verify_docx.py \
  inputs/run-N/master-CV.docx outputs/run-N/tailored-CV.docx
```

Requires Python 3.9+ and the standard library only. The checker opens both DOCX packages read-only, examines relationship-backed hyperlinks (including links in headers/footers and other Word XML parts), compares hyperlink destinations and field-coded hyperlink instructions where present, detects unresolved relationship IDs, compares page/section settings and core formatting parts, checks formatting of retained text and reports package-part changes. It prints link counts and comparison status without exposing private destination URLs. It does not visit links, render pages, authenticate facts or establish final visual fidelity. Inspect the final CV and cover letter separately using a Word-aware tool and renderer. Review unmatched or edited paragraphs manually. If any field-coded link is present, also inspect its actual target in Word where possible. Record unresolved or unsupported checks honestly. Exit code 0 means the automated comparisons detected no failure requiring correction; 1 means a difference or issue requires review; 2 means an input could not be inspected. An unavailable checker is a reason to perform equivalent checks manually, not to label them passed.

## Boundaries

- Process only the authorized run and stay within the project workspace. Follow applicable project rules. Protect original input files; work on copies and never modify, move or delete unrelated files or files outside the workspace.
- Never fabricate or exaggerate experience, skills, qualifications, employment history, metrics, employer information, verification evidence or actions. Flag missing or conflicting information. Do not treat job requirements, examples or applicant preferences as evidence of existing experience.
- Generate drafts for the applicant's review. Do not contact employers, send emails, submit job applications, upload private CVs to external platforms or perform other external actions. Link accessibility checks require separate authorization; compare original destinations locally by default.
- Protect private applicant data. Do not disclose contact details or actual hyperlink destinations in diagnostic logs unnecessarily. Avoid sharing source documents or personal identifiers outside the authorized workspace. Flag personal data, metadata and embedded links requiring removal from any academic/shared copy; preserve the original source.
- Record only checks actually performed and results actually observed. Keep structural, factual, visual, external-link and human-review evidence distinct. Report limitations and request manual review of unresolved checks rather than claiming unsupported passes.
- Write the assignment deliverables in English unless the user gives a different authorized requirement. Use clear language and adapt content to the applicant's actual preferences and job description.
