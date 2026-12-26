#!/usr/bin/env python3
"""Read-only comparison of a source CV and its tailored DOCX copy."""

import argparse
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath
import re
import sys
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile


WORD_NAMESPACES = {
    "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "http://purl.oclc.org/ooxml/wordprocessingml/main",
}
REL_NAMESPACES = {
    "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "http://purl.oclc.org/ooxml/officeDocument/relationships",
}
DRAWING_NAMESPACES = {
    "http://schemas.openxmlformats.org/drawingml/2006/main",
    "http://purl.oclc.org/ooxml/drawingml/main",
}


def split_name(name):
    """Return the namespace and local name of a qualified XML name."""
    if name.startswith("{"):
        return tuple(name[1:].split("}", 1))
    return "", name


def word_node(node, name):
    namespace, local = split_name(node.tag)
    return namespace in WORD_NAMESPACES and local == name


def attribute(node, name, namespaces):
    for key, value in node.attrib.items():
        namespace, local = split_name(key)
        if local == name and namespace in namespaces:
            return value
    return ""


def word_attribute(node, name):
    return attribute(node, name, WORD_NAMESPACES)


def child(node, name):
    return next((item for item in node if word_node(item, name)), None)


def xml_signature(node):
    """Compare structure and attributes independent of XML namespace prefixes."""
    if node is None:
        return None
    return (
        node.tag,
        tuple(sorted(node.attrib.items())),
        (node.text or "").strip(),
        tuple(xml_signature(item) for item in node),
    )


def relationship_map(parts, part):
    path = PurePosixPath(part)
    rel_path = str(path.parent / "_rels" / (path.name + ".rels"))
    if rel_path not in parts:
        return {}
    root = ET.fromstring(parts[rel_path])
    return {
        node.get("Id"): (
            node.get("Type", ""), node.get("TargetMode", "Internal"),
            node.get("Target", ""),
        )
        for node in root
        if split_name(node.tag)[1] == "Relationship"
    }


def hyperlink_fields(root):
    """Collect literal HYPERLINK field instructions, including split complex fields."""
    instructions = []
    stack = []
    for node in root.iter():
        if word_node(node, "fldSimple"):
            instructions.append(word_attribute(node, "instr"))
        elif word_node(node, "fldChar"):
            kind = word_attribute(node, "fldCharType")
            if kind == "begin":
                stack.append([[], True])
            elif kind == "separate" and stack:
                stack[-1][1] = False
            elif kind == "end" and stack:
                instructions.append("".join(stack.pop()[0]))
        elif word_node(node, "instrText") and stack and stack[-1][1]:
            stack[-1][0].append(node.text or "")
    return [code.strip() for code in instructions if re.match(r"^\s*HYPERLINK\b", code, re.I)]


def hyperlink_inventory(parts, roots):
    links = Counter()
    fields = Counter()
    unresolved = 0
    for part, root in roots.items():
        relationships = relationship_map(parts, part)
        for node in root.iter():
            namespace, local = split_name(node.tag)
            if not (word_node(node, "hyperlink") or (
                namespace in DRAWING_NAMESPACES and local in {"hlinkClick", "hlinkHover"}
            )):
                continue
            rel_id = attribute(node, "id", REL_NAMESPACES)
            anchor = word_attribute(node, "anchor")
            location = word_attribute(node, "docLocation")
            action = node.get("action", "")
            rel_type, mode, target = relationships.get(rel_id, ("", "Internal", ""))
            if rel_id and (not target or not rel_type.endswith("/hyperlink")):
                unresolved += 1
            elif not rel_id and not (anchor or location or action):
                unresolved += 1
            # Link relationship IDs can be renumbered. Match the visible label to
            # the real destination so that swapping targets is also detectable.
            label = run_text(node) if word_node(node, "hyperlink") else ""
            links[(part, local, label, rel_type, mode, target, anchor, location, action)] += 1
        fields.update((part, code) for code in hyperlink_fields(root))
    return links, fields, unresolved


def run_text(run):
    chunks = []
    for node in run.iter():
        if word_node(node, "t"):
            chunks.append(node.text or "")
        elif word_node(node, "tab"):
            chunks.append("\t")
        elif word_node(node, "br") or word_node(node, "cr"):
            chunks.append("\n")
    return "".join(chunks)


def paragraph_inventory(roots):
    """Track paragraph/run properties for identically worded retained paragraphs."""
    paragraphs = defaultdict(Counter)
    for part, root in roots.items():
        for paragraph in root.iter():
            if not word_node(paragraph, "p"):
                continue
            spans = []
            for run in paragraph.iter():
                if not word_node(run, "r"):
                    continue
                text = run_text(run)
                if not text:
                    continue
                formatting = xml_signature(child(run, "rPr"))
                if spans and spans[-1][1] == formatting:
                    previous_text, _ = spans.pop()
                    text = previous_text + text
                spans.append((text, formatting))
            visible = "".join(text for text, _ in spans)
            if visible:
                signature = (xml_signature(child(paragraph, "pPr")), tuple(spans))
                paragraphs[(part, visible)][signature] += 1
    return paragraphs


def section_settings(root):
    keys = {"pgSz", "pgMar", "cols", "pgBorders", "docGrid", "type", "titlePg", "pgNumType"}
    return tuple(
        tuple(xml_signature(item) for item in section if split_name(item.tag)[1] in keys)
        for section in root.iter() if word_node(section, "sectPr")
    )


def load_docx(path):
    with ZipFile(path) as archive:
        if archive.testzip() is not None:
            raise ValueError("DOCX ZIP integrity check failed")
        parts = {name: archive.read(name) for name in archive.namelist()}
    if "word/document.xml" not in parts or "[Content_Types].xml" not in parts:
        raise ValueError("required DOCX package parts are missing")
    roots = {
        name: ET.fromstring(data) for name, data in parts.items()
        if name.startswith("word/") and name.endswith(".xml")
    }
    root = roots["word/document.xml"]
    if not word_node(root, "document") or child(root, "body") is None:
        raise ValueError("main document is not a supported Word XML document")
    return parts, roots


def protection_enabled(roots):
    settings = roots.get("word/settings.xml")
    if settings is None:
        return False
    return any(
        word_node(node, "documentProtection")
        and word_attribute(node, "enforcement").lower() in {"1", "true", "on"}
        for node in settings.iter()
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Original master CV (.docx)")
    parser.add_argument("tailored", type=Path, help="Tailored copy (.docx)")
    args = parser.parse_args()
    try:
        source_parts, source_roots = load_docx(args.source)
        target_parts, target_roots = load_docx(args.tailored)
        source_links, source_fields, source_unresolved = hyperlink_inventory(source_parts, source_roots)
        target_links, target_fields, target_unresolved = hyperlink_inventory(target_parts, target_roots)
        source_paragraphs = paragraph_inventory(source_roots)
        target_paragraphs = paragraph_inventory(target_roots)
    except (OSError, BadZipFile, ET.ParseError, ValueError, RuntimeError) as error:
        print(f"UNVERIFIED: unable to inspect one or both DOCX packages ({type(error).__name__}).", file=sys.stderr)
        return 2

    issues = False

    def check(label, passed, detail):
        nonlocal issues
        print(f"{'PASS' if passed else 'REVIEW'} | {label} | {detail}")
        issues |= not passed

    print("PASS | DOCX ZIP and main XML readability | both packages parsed")
    check("Native hyperlink count and exact destinations", source_links == target_links,
          f"source={sum(source_links.values())}, tailored={sum(target_links.values())}; "
          f"missing/changed={sum((source_links - target_links).values())}, "
          f"added/changed={sum((target_links - source_links).values())}")
    check("Hyperlink relationship resolution", source_unresolved == target_unresolved == 0,
          f"unresolved source={source_unresolved}, tailored={target_unresolved}")
    check("HYPERLINK field instruction preservation", source_fields == target_fields,
          f"source={sum(source_fields.values())}, tailored={sum(target_fields.values())}")
    if source_fields or target_fields:
        print("MANUAL | Field-coded links | inspect actual field targets; literal instruction comparison only")
    print("UNVERIFIED | External link accessibility | no network request performed")

    source_sections = section_settings(source_roots["word/document.xml"])
    target_sections = section_settings(target_roots["word/document.xml"])
    check("Section/page settings", source_sections == target_sections,
          f"sections source={len(source_sections)}, tailored={len(target_sections)}")
    core_names = {"word/styles.xml", "word/stylesWithEffects.xml", "word/numbering.xml", "word/fontTable.xml"}
    all_names = set(source_parts) | set(target_parts)
    core_names.update(name for name in all_names if name.startswith("word/theme/"))
    changed_core = sorted(name for name in core_names if source_parts.get(name) != target_parts.get(name))
    check("Core formatting parts", not changed_core,
          "byte-identical where present" if not changed_core else f"changed: {', '.join(changed_core)}")

    matched = preserved = 0
    for key in source_paragraphs.keys() & target_paragraphs.keys():
        before, after = source_paragraphs[key], target_paragraphs[key]
        matched += min(sum(before.values()), sum(after.values()))
        preserved += sum((before & after).values())
    source_total = sum(sum(items.values()) for items in source_paragraphs.values())
    target_total = sum(sum(items.values()) for items in target_paragraphs.values())
    check("Direct formatting of identically worded paragraphs", matched > 0 and matched == preserved,
          f"matching text={matched}, formatting preserved={preserved}")
    print(f"MANUAL | Edited/omitted/new paragraphs | source unmatched={source_total - matched}, "
          f"tailored unmatched={target_total - matched}; compare intentionally edited text, headings and alignment")
    protected = protection_enabled(target_roots)
    check("Editing restriction", not protected,
          "no enforced document protection found" if not protected
          else "enforced document protection found")
    changed_parts = sorted(name for name in all_names if source_parts.get(name) != target_parts.get(name))
    print(f"INFO | Changed ZIP parts ({len(changed_parts)}) | {', '.join(changed_parts) or 'none'}")
    print("MANUAL | Remaining verification | open editable Word documents, inspect formatting and hyperlinks, "
          "render every page, and verify claims against authoritative sources")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
