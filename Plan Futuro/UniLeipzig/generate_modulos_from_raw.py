#!/usr/bin/env python3
"""
Generate modulos.md from a raw-block JSON (bioinformatik-master or informatik-bachelor).

Usage:
    python generate_modulos_from_raw.py <path-to-json>

The JSON must have a top-level "modules" list where each entry has a "raw_block" string.
Outputs modulos.md next to the JSON file.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path


CODE_RE = re.compile(r"^\d{2}-[A-Z0-9]+-[A-Z0-9]+(?:-[A-Z0-9]+)?$")
LP_RE = re.compile(r"(\d+)\s*LP")
DATE_RE = re.compile(r"^\d{1,2}\.\s?\w+ \d{4}$")

FORM_MAP = {
    "Pflicht": "compulsory",
    "Wahlpflicht": "elective",
    "Abschlussarbeit": "thesis",
}

# Lines that are structural noise / section labels (not content)
SKIP_LINES = {
    "Akademischer Grad", "Modulnummer", "Modulform", "Modultitel",
    "Empfohlen für:", "Verantwortlich", "Dauer", "Modulturnus",
    "Lehrformen", "Arbeitsaufwand", "Verwendbarkeit", "Ziele", "Inhalt",
    "Literaturangabe", "Teilnahmevoraussetzungen",
    "Vergabe von Leistungspunkten", "Prüfungsleistungen und -vorleistungen",
    "UNIVERSITÄT LEIPZIG", "Bachelor of Science", "Master of Science",
    # module category labels
    "Vertiefungsmodul", "Kernmodul", "Seminarmodul", "Pflichtmodul",
    "Wahlpflichtmodul", "In-Depth Module", "Key Module", "Seminar Module",
}


def classify_turnus(text: str) -> str:
    t = text.lower()
    has_ws = "wintersemester" in t
    has_ss = "sommersemester" in t
    if has_ws and has_ss:
        return "WS+SS"
    if has_ws:
        return "WS"
    if has_ss:
        return "SS"
    return ""


def get_next_value(lines: list[str], header: str) -> str:
    """Return the first non-empty line that follows `header` in the line list."""
    for i, line in enumerate(lines):
        if line.strip() == header:
            for j in range(i + 1, len(lines)):
                if lines[j].strip():
                    return lines[j].strip()
    return ""


def get_inline_or_next(lines: list[str], header: str) -> str:
    """
    Handle headers where the value may be on the same line (after the header text)
    or on the next non-empty line.
    E.g. 'Modultitel (englisch) Analysis'  or  'Modultitel (englisch)\n\nAnalysis'
    """
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith(header):
            inline = stripped[len(header):].strip()
            if inline:
                return inline
            # Value on next non-empty line
            for j in range(i + 1, len(lines)):
                if lines[j].strip():
                    return lines[j].strip()
    return ""


def get_section_text(raw_block: str, header: str) -> str:
    """
    Return all text after `header` until a date line or end of block.
    Newlines are collapsed to spaces.
    """
    idx = raw_block.find(header)
    if idx < 0:
        return ""
    after = raw_block[idx + len(header):]
    parts: list[str] = []
    for line in after.splitlines():
        s = line.strip()
        if DATE_RE.match(s):
            break
        if s:
            parts.append(s)
    return " ".join(parts).strip()


def _is_structural(line: str) -> bool:
    return (
        line in SKIP_LINES
        or CODE_RE.match(line) is not None
        or line in FORM_MAP
        or line.startswith("Modultitel (englisch)")
        or line.startswith("Master of Science")
        or line.startswith("Bachelor of Science")
        or line.startswith("UNIVERSITÄT")
    )


def _collect_title(non_empty: list[str], start: int) -> str:
    """Collect consecutive content lines starting at index `start`."""
    parts: list[str] = []
    for line in non_empty[start:]:
        if _is_structural(line):
            break
        parts.append(line)
    return " ".join(parts).strip()


def get_title(non_empty: list[str], code: str, form_type: str) -> str:
    """
    Extract the module title. Handles two PDF layout variants:
    - Standard: 'Modultitel' → next non-structural line is the title.
    - Non-standard (bioinformatik): 'Modultitel' appears before the code, so
      the title is actually the first content line(s) AFTER the form type.
    """
    # Try standard: collect lines after "Modultitel" that are content
    for i, line in enumerate(non_empty):
        if line == "Modultitel":
            for j in range(i + 1, len(non_empty)):
                candidate = non_empty[j]
                if not _is_structural(candidate):
                    return _collect_title(non_empty, j)
            break

    # Fallback (Pattern B): collect content lines after the form type
    found_form = False
    for i, line in enumerate(non_empty):
        if line == form_type:
            found_form = True
            continue
        if found_form and not _is_structural(line):
            return _collect_title(non_empty, i)

    return code  # last resort


def parse_block(raw_block: str) -> dict | None:
    lines = raw_block.splitlines()
    stripped_lines = [l.strip() for l in lines]
    non_empty = [l for l in stripped_lines if l]

    # Find the module code: first line that is a standalone code
    code = None
    for line in non_empty:
        if CODE_RE.match(line):
            code = line
            break
    if not code:
        return None

    # Module form (Pflicht / Wahlpflicht)
    module_form_de = ""
    for line in non_empty:
        if line in FORM_MAP:
            module_form_de = line
            break
    module_type = FORM_MAP.get(module_form_de, "elective")

    # Title
    title = get_title(non_empty, code, module_form_de)

    # English title (may be inline or next line)
    title_en = get_inline_or_next(stripped_lines, "Modultitel (englisch)")
    if not title_en:
        title_en = title

    # Recommended semester
    recommended = get_next_value(non_empty, "Empfohlen für:")

    # Modulturnus
    turnus = get_next_value(non_empty, "Modulturnus")

    # LP
    arbeitsaufwand = get_next_value(non_empty, "Arbeitsaufwand")
    lp_match = LP_RE.search(arbeitsaufwand)
    lp = int(lp_match.group(1)) if lp_match else None

    # Examinations
    exams = get_section_text(raw_block, "Prüfungsleistungen und -vorleistungen")

    return {
        "code": code,
        "title": title,
        "title_en": title_en,
        "lp": lp,
        "type": module_type,
        "recommended": recommended,
        "turnus": turnus,
        "season": classify_turnus(turnus),
        "exams": exams,
    }


def escape_cell(text: str) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


_PROGRAM_META = {
    "Master of Science Bioinformatik": {
        "studiengang": "Master of Science Bioinformatik",
        "typ": "Master of Science",
        "dauer_semester": 4,
        "ects_gesamt": 120,
    },
    "Bachelor of Science Informatik": {
        "studiengang": "Bachelor of Science Informatik",
        "typ": "Bachelor of Science",
        "dauer_semester": 6,
        "ects_gesamt": 180,
    },
}


def _get_meta(data: dict, json_path: Path) -> dict:
    marker = data.get("module_marker", "")
    for key, meta in _PROGRAM_META.items():
        if key in marker:
            return meta
    return {
        "studiengang": marker or json_path.stem,
        "typ": "Bachelor of Science",
        "dauer_semester": 6,
        "ects_gesamt": 180,
    }


def generate(json_path: Path) -> None:
    with json_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    raw_modules = data.get("modules") or data.get("module") or []
    meta = _get_meta(data, json_path)
    program_name = meta["studiengang"]

    parsed = []
    for entry in raw_modules:
        raw = entry.get("raw_block", "")
        if not raw:
            continue
        result = parse_block(raw)
        if result:
            parsed.append(result)

    parsed_sorted = sorted(parsed, key=lambda m: m["code"].upper())

    # ── modulos.md ──────────────────────────────────────────────────
    lines: list[str] = []
    lines.append(f"# {program_name} – Módulos")
    lines.append("")
    lines.append("| Código | Nombre | LP | Tipo | Semestre recomendado | Oferta (Modulturnus) | WS/SS | Examinations & pre-exam requirements |")
    lines.append("|--------|--------|----|------|----------------------|-----------------------|-------|----------------------------------------|")

    for m in parsed_sorted:
        row = (
            f"| {escape_cell(m['code'])} "
            f"| {escape_cell(m['title'])} "
            f"| {escape_cell(m['lp'] or '')} "
            f"| {escape_cell(m['type'])} "
            f"| {escape_cell(m['recommended'])} "
            f"| {escape_cell(m['turnus'])} "
            f"| {escape_cell(m['season'])} "
            f"| {escape_cell(m['exams'])} |"
        )
        lines.append(row)

    md_path = json_path.parent / "modulos.md"
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {len(parsed_sorted)} modules -> {md_path}")

    # ── structured JSON (compatible with modulos.html) ──────────────
    structured: list[dict] = []
    for m in parsed_sorted:
        tf: list[dict] = [{"label": "Module type", "value": m["type"]}]
        if m["lp"]:
            tf.append({"label": "Module number and ECTS", "value": [m["code"], f"{m['lp']} CP"]})
        if m["recommended"]:
            tf.append({"label": "Recommended for", "value": m["recommended"]})
        if m["turnus"]:
            tf.append({"label": "Module availability", "value": m["turnus"]})
        if m["exams"]:
            tf.append({"label": "Examinations and pre-examination requirements", "value": m["exams"]})
        structured.append({
            "code": m["code"],
            "title_full": m["title"],
            "title_en": m["title_en"],
            "lp": m["lp"],
            "table_fields": tf,
        })

    out_json = {
        "studiengang": meta["studiengang"],
        "universität": "Universität Leipzig",
        "typ": meta["typ"],
        "dauer_semester": meta["dauer_semester"],
        "ects_gesamt": meta["ects_gesamt"],
        "module": structured,
    }
    stem = json_path.stem.replace("-from-md", "")
    json_out_path = json_path.parent / f"{stem}-parsed.json"
    json_out_path.write_text(json.dumps(out_json, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote structured JSON ({len(structured)} modules) -> {json_out_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python generate_modulos_from_raw.py <path-to-json>")
        sys.exit(1)
    generate(Path(sys.argv[1]))
