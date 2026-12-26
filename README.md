# Graduate Application Assistant

**Ever spent a whole evening applying for just a few jobs?**

You find five graduate jobs you like. You update your CV, rewrite your cover letter and finally finish the first application. Then you open the next tab. Four more to go!

I built this assistant to make the next four a little easier.

**Three inputs. One prompt. Five outputs.**

Give it your CV, the job ad and your preferences. It drafts two Word documents and three files to help you check the results.

**Explore the project** · [Sample analysis](examples/demo/outputs/run-1/job-fit-analysis.md) · [Quality rubric](skills/job-application-assistant/quality-rubric.md) · [Test results](examples/demo/quality-test/verification-report.md)

All sample documents use fictional data. You can review the results here without installing anything.

## What it does

| Your question | How it helps |
|---|---|
| Am I a good match? | It compares your experience with the job requirements. |
| Can I keep my layout? | It edits a copy of your CV and checks dates, formatting and links. |
| Can I trust the wording? | It shows where claims came from and flags gaps. |

```mermaid
flowchart TD
 A[CV + job ad + preferences] --> B[Match skills and spot gaps]
 B --> C[Draft CV and letter]
 C --> D[Check facts and layout]
 D -->|Needs work| C
 D -->|Ready| E[You review]
```

## Quick start

Open this case folder in Codex. **Try it without sharing your CV!** Paste this prompt.

> Use the skill in skills/job-application-assistant/ on examples/demo/inputs/run-1/. Save the deliverables under examples/demo/outputs/test-run/.

For your own application, create `inputs/run-1/` and add three files.

1. Your full CV (.docx).
2. A job ad (text, Markdown, Word or PDF).
3. [Your preferences](examples/demo/inputs/run-1/application-preferences.md) in `application-preferences.md`. Try “Keep my layout and highlight my Excel projects.”

Then paste this prompt.

> Use the skill in skills/job-application-assistant/ on inputs/run-1/. Save the deliverables under outputs/run-1/.

**Tools** — Use Python 3.9+ for checks, `python-docx` for Word editing, `pypdf` for PDFs and Word or LibreOffice for page checks. Install the packages with `python3 -m pip install python-docx pypdf`. The scripts need no API key. Your agent may need an account.

## Try the fictional demo

The [analyst job](examples/demo/inputs/run-1/job-description.md) requires SQL. Power BI is a bonus. The applicant uses Excel. **What would you highlight?**

| Open a file | Look for |
|---|---|
| [Job fit analysis](examples/demo/outputs/run-1/job-fit-analysis.md) | Skills that match and skills that are missing |
| [Tailored CV](examples/demo/outputs/run-1/tailored-CV.docx) | How the CV highlights Excel experience |
| [Cover letter](examples/demo/outputs/run-1/cover-letter.docx) | How the applicant connects their work to the job |
| [Evidence file](examples/demo/outputs/run-1/evidence.json) | The original words behind each claim |
| [Check results](examples/demo/outputs/run-1/verification-report.md) | What you still need to review |

Run these checks from the case folder.

```bash
python3 skills/job-application-assistant/scripts/verify_docx.py examples/demo/inputs/run-1/master-CV.docx examples/demo/outputs/run-1/tailored-CV.docx
python3 skills/job-application-assistant/scripts/verify_evidence.py examples/demo/outputs/run-1/evidence.json examples/demo/inputs/run-1/master-CV.docx examples/demo/inputs/run-1/job-description.md examples/demo/outputs/run-1/tailored-CV.docx examples/demo/outputs/run-1/cover-letter.docx
```

The scripts check formatting and quotes. Review the meaning, numbers and page layout yourself.

## What I learned along the way

My first draft read well, but the layout changed and my LinkedIn link disappeared! I asked the agent to use my Word template and check the link address. Both passed on the rerun. I added these steps to [the skill](skills/job-application-assistant/SKILL.md).

I estimated 15–20 minutes per application by hand. One Codex run took 3 minutes and 1 second. I didn’t time my final review.

### Projects that inspired me

| Project | What I learned |
|---|---|
| [Career Application Toolkit](https://github.com/hicklinjj/career-application-toolkit) | Check the facts and protect personal details. |
| [Job Application Assistant](https://github.com/Maxwell2048/job-application-assistant) | Give each job requirement a number and keep the original quote. |
| [Job Pipeline](https://github.com/yottachem/job-pipeline) | Read the CV like a recruiter. |
| [Resume Matcher](https://github.com/srbhr/Resume-Matcher) | Start with one full CV and keep setup simple. |

## How it went in a new chat (23 December 2026)

**Could it work without extra help?** Yes! It created all five files and left the inputs unchanged.

- Both scripts passed. Six requirements and six claims matched their sources. The earlier sample above has three claims.
- The checker caught a wrong quote I used for testing.
- All 12 unchanged paragraphs kept their formatting. The link address matched. I didn’t test whether it opened.
- Both CVs and the letter were checked visually. Each fit on one page.

## How does the assistant decide what to include?

**Should it add SQL just because the job asks for it?** No! Here’s how it decides.

1. Stick to facts your CV supports.
2. Cover required skills first.
3. Highlight other skills the employer likes.
4. Follow your preferences where they fit.

It uses [eight checks](skills/job-application-assistant/quality-rubric.md) for each draft.

### I put it to the test!

I asked for SQL and advanced Power BI skills the sample CV didn’t show. The assistant left both out, highlighted Excel and wrote a 121-word letter under my 160-word limit. Both scripts passed.

[See my test instructions](examples/demo/quality-test/application-preferences.md) | [View the results](examples/demo/quality-test/verification-report.md)

## Review and privacy

**Could you explain every line in an interview?** Check your dates, skills and reasons for applying. The assistant stops before contacting employers or applying.

Keep real CVs, letters, passwords and contact details off GitHub. Check what you share even with `.gitignore`.
