#!/usr/bin/env python3
"""Verify exact source references in an application evidence ledger; no network access."""
import argparse
import json
import re
import sys
from pathlib import Path
from collections import Counter
from xml.etree import ElementTree as ET
from zipfile import ZipFile, BadZipFile


def normalize(text):
    return ' '.join(text.split())


def read_text(path):
    if path.suffix.lower() == '.docx':
        with ZipFile(path) as archive:
            root = ET.fromstring(archive.read('word/document.xml'))
        ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        return '\n'.join(''.join(n.text or '' for n in p.findall('.//w:t', ns)) for p in root.findall('.//w:p', ns))
    if path.suffix.lower() == '.pdf':
        from pypdf import PdfReader
        return '\n'.join(page.extract_text() or '' for page in PdfReader(path).pages)
    return path.read_text(encoding='utf-8')


def verify(ledger, cv, jd, tailored):
    errors = []
    requirements = ledger.get('requirements', [])
    claims = ledger.get('claims', [])
    if not requirements or not claims:
        errors.append('Ledger must contain requirements and claims.')
    ids = [r['id'] for r in requirements]
    if len(ids) != len(set(ids)):
        errors.append('Duplicate requirement ID.')
    allowed = {'direct', 'transferable', 'gap', 'unverified'}
    for r in requirements:
        label = r['id']
        if r['priority'] not in {'required', 'preferred', 'unspecified'} or r['status'] not in allowed:
            errors.append(f'{label}: invalid priority or status')
        if not normalize(r['jd_quote']) or normalize(r['jd_quote']) not in jd:
            errors.append(f'{label}: job quotation missing from source')
        quotes = r['cv_quotes']
        if r['status'] in {'direct', 'transferable'} and not quotes:
            errors.append(f'{label}: match requires evidence')
        for quote in quotes:
            if not normalize(quote) or normalize(quote) not in cv:
                errors.append(f'{label}: CV quotation missing from source')
        if not r['reason'].strip():
            errors.append(f'{label}: missing rationale')
    claim_ids = [c['id'] for c in claims]
    if len(claim_ids) != len(set(claim_ids)):
        errors.append('Duplicate claim ID.')
    for c in claims:
        label = c['id']; target = c['document']
        if target not in tailored:
            errors.append(f'{label}: unknown document'); continue
        quote = normalize(c['draft_quote'])
        if not quote or quote not in tailored[target]:
            errors.append(f'{label}: draft quotation missing from output')
        if c['kind'] not in {'applicant_fact', 'employer_fact', 'proposed_motivation'}:
            errors.append(f'{label}: invalid claim kind'); continue
        source = cv if c['kind'] == 'applicant_fact' else jd
        evidence = c['source_quotes']
        if c['kind'] != 'proposed_motivation' and not evidence:
            errors.append(f'{label}: factual claim requires evidence')
        for item in evidence:
            if not normalize(item) or normalize(item) not in source:
                errors.append(f'{label}: evidence quotation missing from source')
        if c['kind'] == 'applicant_fact':
            # Literal digit tokens are a conservative guard against invented quantities.
            pattern = r'(?<!\w)\d[\d,]*(?:\.\d+)?(?:%|\+)?'
            evidence_numbers = {n.replace(',', '') for n in re.findall(pattern, ' '.join(evidence))}
            draft_numbers = {n.replace(',', '') for n in re.findall(pattern, quote)}
            if not draft_numbers <= evidence_numbers:
                errors.append(f'{label}: numeric token absent from cited applicant evidence')
        if not c['reason'].strip():
            errors.append(f'{label}: missing reasoning')
        if any(rid not in ids for rid in c['requirement_ids']):
            errors.append(f'{label}: unknown requirement ID')
    for document in tailored:
        if not any(c['document'] == document and c['kind'] == 'applicant_fact' for c in claims):
            errors.append(f'{document}: missing applicant fact entries')
    print('Requirement counts:', dict(Counter((r['priority'] + '/' + r['status']) for r in requirements)))
    print('Claim entries:', len(claims))
    for error in errors:
        print('REVIEW:', error)
    print('MANUAL: check semantic support, completeness, numerical meaning and layout; exact quotes alone do not establish factual accuracy.')
    return 1 if errors else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('ledger', 'master_cv', 'job_description', 'tailored_cv', 'cover_letter'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    try:
        ledger = json.loads(args.ledger.read_text(encoding='utf-8'))
        cv, jd, tailored, letter = [normalize(read_text(p)) for p in (args.master_cv, args.job_description, args.tailored_cv, args.cover_letter)]
        if not all((cv, jd, tailored, letter)):
            raise ValueError('Empty text extraction')
        result = verify(ledger, cv, jd, {'tailored-CV.docx': tailored, 'cover-letter.docx': letter})
    except (OSError, ValueError, KeyError, TypeError, AttributeError, ImportError, ET.ParseError, BadZipFile) as e:
        print('UNVERIFIED: could not inspect ledger or input:', type(e).__name__)
        return 2
    print('PASS: evidence references resolved.' if result == 0 else 'FAIL: evidence references need correction.')
    return result


if __name__ == '__main__':
    sys.exit(main())
