#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


STUDY_PROGRAM = "B.Sc. International Physics Studies Program (Honours)"
UNIVERSITY = "Universität Leipzig"

CODE_RE = re.compile(r"^(?:10|12|30)-[A-Z]{3}-[A-Z0-9]+$")

TAB_HEADERS = [
    "Modultitel",
    "Modultitel (englisch)",
    "Empfohlen für:",
    "Verantwortlich",
    "Dauer",
    "Modulturnus",
    "Lehrformen",
    "Arbeitsaufwand",
    "Verwendbarkeit",
    "Ziele",
    "Inhalt",
    "Literaturangabe",
]

PLAIN_HEADERS = [
    "Teilnahmevoraussetzungen",
    "Vergabe von Leistungspunkten",
    "Prüfungsleistungen und -vorleistungen",
]

LABEL_MAP = {
    "Empfohlen für:": "Recommended for",
    "Verantwortlich": "Responsible",
    "Dauer": "Duration",
    "Modulturnus": "Module availability",
    "Lehrformen": "Teaching units (SWS / tutorial hours / private study hours)",
    "Arbeitsaufwand": "Workload",
    "Verwendbarkeit": "Applicable for",
    "Teilnahmevoraussetzungen": "Prerequisites",
    "Ziele": "Objectives",
    "Inhalt": "Content",
    "Literaturangabe": "Literature",
    "Vergabe von Leistungspunkten": "Credit point allocation",
    "Prüfungsleistungen und -vorleistungen": "Examinations and pre-examination requirements",
}

FORM_MAP = {
    "Pflicht": "compulsory",
    "Wahlpflicht": "elective",
    "Abschlussarbeit": "thesis",
}

SUPPLEMENTAL_MODULES = {
    "12-PHY-BITH": {
        "title_full": "Bachelor Thesis (23 weeks)",
        "title_en": "Bachelor Thesis (23 weeks)",
        "lp": 10,
        "table_fields": [
            {"label": "Module type", "value": "thesis"},
            {"label": "Module number and ECTS", "value": ["12-PHY-BITH", "10 CP"]},
            {"label": "Recommended for", "value": "8. Semester"},
            {"label": "Duration", "value": "1 Semester"},
            {"label": "Workload", "value": "10 LP = 300 Arbeitsstunden (Workload)"},
            {"label": "Applicable for", "value": "- B.Sc. IPSP"},
        ],
    },
    "12-PHY-BWNUM": {
        "title_full": "Numerical Methods in Physics",
        "title_en": "Numerical Methods in Physics",
        "lp": 5,
        "table_fields": [
            {"label": "Module type", "value": "elective"},
            {"label": "Module number and ECTS", "value": ["12-PHY-BWNUM", "5 CP"]},
            {"label": "Recommended for", "value": "4. Semester"},
            {"label": "Duration", "value": "1 Semester"},
            {"label": "Workload", "value": "5 LP = 150 Arbeitsstunden (Workload)"},
            {"label": "Applicable for", "value": "- B.Sc. IPSP"},
            {"label": "Content", "value": "Empfohlenes nichtphysikalisches Wahlpflichtmodul gemäß Studienverlaufsplan."},
        ],
    },
    "12-PHY-BMWMED1": {
        "title_full": "Introduction to Medical Physics 1",
        "title_en": "Introduction to Medical Physics 1",
        "lp": 5,
        "table_fields": [
            {"label": "Module type", "value": "elective"},
            {"label": "Module number and ECTS", "value": ["12-PHY-BMWMED1", "5 CP"]},
            {"label": "Recommended for", "value": "5./6./7./8. Semester"},
            {"label": "Module availability", "value": "jedes Semester"},
            {"label": "Duration", "value": "1 Semester"},
            {"label": "Workload", "value": "5 LP = 150 Arbeitsstunden (Workload)"},
            {"label": "Responsible", "value": "Leiter:in der Abteilung Biotechnologie und Biomedizin"},
            {"label": "Applicable for", "value": "B.Sc. Physik\nB.Sc. IPSP (Honours)\nM.Sc. IPSP"},
            {"label": "Prerequisites", "value": "keine"},
        ],
    },
    "12-PHY-BMWMMP1": {
        "title_full": "Introduction to General Relativity",
        "title_en": "Introduction to General Relativity",
        "lp": 5,
        "table_fields": [
            {"label": "Module type", "value": "elective"},
            {"label": "Module number and ECTS", "value": ["12-PHY-BMWMMP1", "5 CP"]},
            {"label": "Recommended for", "value": "6./8. Semester"},
            {"label": "Module availability", "value": "jedes Sommersemester"},
            {"label": "Duration", "value": "1 Semester"},
            {"label": "Workload", "value": "5 LP = 150 Arbeitsstunden (Workload)"},
            {"label": "Responsible", "value": "Leitung der Abteilung Mathematische Physik"},
            {"label": "Applicable for", "value": "B.Sc. International Physics Studies Program\nB.Sc. Physik\nM.Sc. IPSP"},
            {"label": "Prerequisites", "value": "keine"},
        ],
    },
    "12-PHY-BMWQMAT": {
        "title_full": "Quantum Matter",
        "title_en": "Quantum Matter",
        "lp": 5,
        "table_fields": [
            {"label": "Module type", "value": "elective"},
            {"label": "Module number and ECTS", "value": ["12-PHY-BMWQMAT", "5 CP"]},
            {"label": "Recommended for", "value": "5./7. Semester"},
            {"label": "Module availability", "value": "jedes Wintersemester"},
            {"label": "Duration", "value": "1 Semester"},
            {"label": "Workload", "value": "5 LP = 150 Arbeitsstunden (Workload)"},
            {"label": "Responsible", "value": "Leiter:in Arbeitsgruppe Quantenoptik"},
            {"label": "Applicable for", "value": "B.Sc. International Physics Studies Program\nB.Sc. Physik"},
            {"label": "Prerequisites", "value": "keine"},
        ],
    },
    "12-PHY-BMWQTPR": {
        "title_full": "Quantum Technology - Lab Course",
        "title_en": "Quantum Technology - Lab Course",
        "lp": 5,
        "table_fields": [
            {"label": "Module type", "value": "elective"},
            {"label": "Module number and ECTS", "value": ["12-PHY-BMWQTPR", "5 CP"]},
            {"label": "Recommended for", "value": "6./8. Semester"},
            {"label": "Module availability", "value": "jedes Sommersemester"},
            {"label": "Duration", "value": "1 Semester"},
            {"label": "Workload", "value": "5 LP = 150 Arbeitsstunden (Workload)"},
            {"label": "Responsible", "value": "Leiter:in der Abteilung Angewandte Quantensysteme"},
            {"label": "Applicable for", "value": "B.Sc. International Physics Studies Program\nB.Sc. Physik"},
            {"label": "Prerequisites", "value": "Teilnahme am Modul 12-PHY-BMWQT1"},
        ],
    },
    "12-PHY-BW3HL1": {
        "title_full": "Semiconductor Physics I",
        "title_en": "Semiconductor Physics I",
        "lp": 10,
        "table_fields": [
            {"label": "Module type", "value": "elective"},
            {"label": "Module number and ECTS", "value": ["12-PHY-BW3HL1", "10 CP"]},
            {"label": "Recommended for", "value": "5./7. Semester"},
            {"label": "Module availability", "value": "jedes Wintersemester"},
            {"label": "Duration", "value": "1 Semester"},
            {"label": "Workload", "value": "10 LP = 300 Arbeitsstunden (Workload)"},
            {"label": "Responsible", "value": "Leiter:in der Abteilung Halbleiterphysik"},
            {"label": "Applicable for", "value": "- B.Sc. Physik\n- B.Sc. IPSP"},
            {"label": "Prerequisites", "value": "keine"},
        ],
    },
    "12-PHY-MWPCQM1": {
        "title_full": "Practical Course: Quantum Theory of Condensed Matter",
        "title_en": "Practical Course: Quantum Theory of Condensed Matter",
        "lp": 5,
        "table_fields": [
            {"label": "Module type", "value": "elective"},
            {"label": "Module number and ECTS", "value": ["12-PHY-MWPCQM1", "5 CP"]},
            {"label": "Recommended for", "value": "5./6./7./8. Semester"},
            {"label": "Module availability", "value": "jedes Semester"},
            {"label": "Duration", "value": "1 Semester"},
            {"label": "Workload", "value": "5 LP = 150 Arbeitsstunden (Workload)"},
            {"label": "Applicable for", "value": "M.Sc. Physics\nM.Sc. Mathematical Physics\nM.Sc. International Physics Studies Program\nB.Sc. International Physics Studies Program (Honours)"},
        ],
    },
    "12-PHY-MWPCQM2": {
        "title_full": "Physics of Driven and Open Quantum Systems",
        "title_en": "Physics of Driven and Open Quantum Systems",
        "lp": 5,
        "table_fields": [
            {"label": "Module type", "value": "elective"},
            {"label": "Module number and ECTS", "value": ["12-PHY-MWPCQM2", "5 CP"]},
            {"label": "Recommended for", "value": "5./6./7./8. Semester"},
            {"label": "Module availability", "value": "mindestens einmal alle 2 Jahre"},
            {"label": "Duration", "value": "1 Semester"},
            {"label": "Workload", "value": "5 LP = 150 Arbeitsstunden (Workload)"},
            {"label": "Applicable for", "value": "B.Sc. International Physics Studies Program (Honours)\nM.Sc. Physics\nM.Sc. International Physics Studies Program\nM.Sc. Mathematical Physics"},
        ],
    },
    "12-PHY-MWPCQM3": {
        "title_full": "Geometry and Topology in Quantum Matter",
        "title_en": "Geometry and Topology in Quantum Matter",
        "lp": 5,
        "table_fields": [
            {"label": "Module type", "value": "elective"},
            {"label": "Module number and ECTS", "value": ["12-PHY-MWPCQM3", "5 CP"]},
            {"label": "Recommended for", "value": "5./6./7./8. Semester"},
            {"label": "Module availability", "value": "mindestens einmal alle 2 Jahre"},
            {"label": "Duration", "value": "1 Semester"},
            {"label": "Workload", "value": "5 LP = 150 Arbeitsstunden (Workload)"},
            {"label": "Applicable for", "value": "B.Sc. International Physics Studies Program (Honours)\nM.Sc. Physics\nM.Sc. International Physics Studies Program\nM.Sc. Mathematical Physics"},
        ],
    },
    "12-PHY-MWPAMR1": {
        "title_full": "Magnetic Resonance and Imaging in Soft Matter",
        "title_en": "Magnetic Resonance and Imaging in Soft Matter",
        "lp": 5,
        "table_fields": [
            {"label": "Module type", "value": "elective"},
            {"label": "Module number and ECTS", "value": ["12-PHY-MWPAMR1", "5 CP"]},
            {"label": "Recommended for", "value": "6./8. Semester"},
            {"label": "Module availability", "value": "jedes Sommersemester"},
            {"label": "Duration", "value": "1 Semester"},
            {"label": "Workload", "value": "5 LP = 150 Arbeitsstunden (Workload)"},
            {"label": "Responsible", "value": "Leiter:in der Abteilung Angewandte Magnetische Resonanz"},
            {"label": "Applicable for", "value": "M.Sc. Physics\nM.Sc. International Physics Studies Program\nB.Sc. International Physics Studies Program (Honours)"},
            {"label": "Prerequisites", "value": "Teilnahme im Modul \"Spinresonanz I\" (12-PHY-BW3MQ1) ist empfohlen"},
        ],
    },
    "12-PHY-MWPEMSP": {
        "title_full": "Single-Molecule Spectroscopy",
        "title_en": "Single-Molecule Spectroscopy",
        "lp": 5,
        "table_fields": [
            {"label": "Module type", "value": "elective"},
            {"label": "Module number and ECTS", "value": ["12-PHY-MWPEMSP", "5 CP"]},
            {"label": "Recommended for", "value": "7. Semester"},
            {"label": "Module availability", "value": "jedes Wintersemester"},
            {"label": "Duration", "value": "1 Semester"},
            {"label": "Workload", "value": "5 LP = 150 Arbeitsstunden (Workload)"},
            {"label": "Responsible", "value": "Leitung der Abteilung Molekulare Biophysik"},
            {"label": "Applicable for", "value": "B.Sc. IPSP\nM.Sc. Physics\nM.Sc. Physik\nM.Sc. IPSP"},
            {"label": "Prerequisites", "value": "keine"},
        ],
    },
    "12-PHY-MWPMMP1": {
        "title_full": "Black Holes",
        "title_en": "Black Holes",
        "lp": 10,
        "table_fields": [
            {"label": "Module type", "value": "elective"},
            {"label": "Module number and ECTS", "value": ["12-PHY-MWPMMP1", "10 CP"]},
            {"label": "Recommended for", "value": "6./8. Semester"},
            {"label": "Module availability", "value": "jedes Sommersemester"},
            {"label": "Duration", "value": "1 Semester"},
            {"label": "Workload", "value": "10 LP = 300 Arbeitsstunden (Workload)"},
            {"label": "Applicable for", "value": "B.Sc. IPSP (Honours)\nM.Sc. IPSP\nM.Sc. Physics\nM.Sc. Mathematical Physics"},
        ],
    },
    "12-PHY-MWPMON3": {
        "title_full": "Active Matter Physics",
        "title_en": "Active Matter Physics",
        "lp": 5,
        "table_fields": [
            {"label": "Module type", "value": "elective"},
            {"label": "Module number and ECTS", "value": ["12-PHY-MWPMON3", "5 CP"]},
            {"label": "Recommended for", "value": "6./8. Semester"},
            {"label": "Module availability", "value": "jedes Sommersemester"},
            {"label": "Duration", "value": "1 Semester"},
            {"label": "Workload", "value": "5 LP = 150 Arbeitsstunden (Workload)"},
            {"label": "Responsible", "value": "Leiter:in der Abteilung Molekulare Nanophotonik"},
            {"label": "Applicable for", "value": "B.Sc. IPSP\nM.Sc. Physics\nM.Sc. Physik\nM.Sc. IPSP"},
            {"label": "Prerequisites", "value": "keine"},
        ],
    },
}


def fix_text(text: str) -> str:
    replacements = {
        "f¸r": "für",
        "Pr¸fung": "Prüfung",
        "Pr¸fungs": "Prüfungs",
        "Pr‰senzzeit": "Präsenzzeit",
        "m¸ndlich": "mündlich",
        "kˆnnen": "können",
        "lˆsen": "lösen",
        "erl‰utern": "erläutern",
        "Ver‰nderlichen": "Veränderlichen",
        "st‰ndig": "ständig",
        "N‰heres": "Näheres",
        "Wˆrter": "Wörter",
        "W‰rme": "Wärme",
        "W‰rmekapazität": "Wärmekapazität",
        "Schˆdinger": "Schrödinger",
        "Schrˆdinger": "Schrödinger",
        "Molek¸l": "Molekül",
        "Molek¸le": "Moleküle",
        "Molek¸lorbitale": "Molekülorbitale",
        "Quantenmechanik": "Quantenmechanik",
        "Festkˆrper": "Festkörper",
        "Festkˆrperphysik": "Festkörperphysik",
        "Einf¸hrung": "Einführung",
        "zur¸ck": "zurück",
        "auﬂ": "auf",
        "ﬂ": "ß",
        "ƒ": "Ä",
        "ˆ": "ö",
        "‰": "ä",
        "‹": "Ü",
        "ï": "•",
        "÷": "Ö",
        "È": "é",
        "¯": "ö",
        "\r": "",
        "Teilnahmevoraus- setzungen": "Teilnahmevoraussetzungen",
        "Vergabe von Leis- tungspunkten": "Vergabe von Leistungspunkten",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text


def is_probably_json(text: str) -> bool:
    stripped = text.lstrip()
    if not stripped.startswith("{"):
        return False
    try:
        json.loads(text)
        return True
    except json.JSONDecodeError:
        return False


def extract_lp(workload: str) -> int | None:
    match = re.search(r"(\d+)\s*LP", workload or "")
    return int(match.group(1)) if match else None


def parse_teaching_units(value: str):
    unit_pattern = re.compile(
        r"•\s*([^\"\n]+?)\s+\"([^\"]+)\"\s+\(([^)]+)\)\s*=\s*(\d+)\s*h\s*Präsenzzeit\s*und\s*(\d+)\s*h\s*Selbststudium\s*=\s*(\d+)\s*h",
        re.MULTILINE,
    )
    units = []
    for match in unit_pattern.finditer(value):
        units.append(
            {
                "Typ": match.group(1).strip(),
                "Titel": match.group(2).strip(),
                "SWS": match.group(3).strip(),
                "Präsenzzeit (h)": match.group(4).strip(),
                "Selbststudium (h)": match.group(5).strip(),
                "Studentische Arbeitszeit in Stunden": match.group(6).strip(),
            }
        )
    return units if units else value


def normalize_block_text(lines: list[str]) -> list[str]:
    text = "\n".join(lines)
    text = fix_text(text)

    for header in TAB_HEADERS:
        text = text.replace(f" {header}\t", f"\n{header}\t")
        text = text.replace(f"\t{header}\t", f"\n{header}\t")

    for header in PLAIN_HEADERS:
        text = text.replace(f" {header}", f"\n{header}")
        text = text.replace(f"\t{header}", f"\n{header}")

    text = text.replace("\n\n\n", "\n\n")
    return text.splitlines()


def parse_block(block_lines: list[str]) -> dict | None:
    lines = normalize_block_text(block_lines)
    lines = [line.rstrip() for line in lines if line.strip()]
    if not lines:
        return None

    code = next((line.strip() for line in lines if CODE_RE.match(line.strip())), None)
    if not code:
        return None

    module_type_de = ""
    after_code = False
    for line in lines:
        stripped = line.strip()
        if stripped == code:
            after_code = True
            continue
        if after_code and stripped in FORM_MAP:
            module_type_de = stripped
            break

    data: dict[str, str] = {}
    current_key = None
    current_value: list[str] = []

    def flush():
        nonlocal current_key, current_value
        if current_key:
            data[current_key] = "\n".join(v for v in current_value if v.strip()).strip()
        current_key = None
        current_value = []

    skip_lines = {
        "Bachelor of Science International Physics Studies Program (Honours)",
        "Akademischer Grad",
        "Modulnummer",
        "Modulform",
        "Bachelor of Science",
        code,
        module_type_de,
    }

    for line in lines:
        stripped = line.strip()
        if not stripped or stripped in skip_lines:
            continue

        matched_header = False
        for header in TAB_HEADERS:
            prefix = f"{header}\t"
            if stripped.startswith(prefix):
                flush()
                current_key = header
                current_value = [stripped[len(prefix):].strip()]
                matched_header = True
                break
        if matched_header:
            continue

        if stripped in PLAIN_HEADERS:
            flush()
            current_key = stripped
            current_value = []
            continue

        if current_key:
            current_value.append(stripped)

    flush()

    title_full = data.get("Modultitel", code)
    title_en = data.get("Modultitel (englisch)", title_full)
    lp = extract_lp(data.get("Arbeitsaufwand", ""))

    table_fields = [
        {"label": "Module type", "value": FORM_MAP.get(module_type_de, module_type_de.lower() or "elective")}
    ]

    if lp is not None:
        table_fields.append({"label": "Module number and ECTS", "value": [code, f"{lp} CP"]})

    ordered_keys = [
        "Empfohlen für:",
        "Verantwortlich",
        "Dauer",
        "Modulturnus",
        "Arbeitsaufwand",
        "Verwendbarkeit",
        "Teilnahmevoraussetzungen",
        "Ziele",
        "Inhalt",
        "Lehrformen",
        "Literaturangabe",
        "Vergabe von Leistungspunkten",
        "Prüfungsleistungen und -vorleistungen",
    ]

    for key in ordered_keys:
        if key not in data or not data[key]:
            continue
        value = data[key]
        if key == "Lehrformen":
            value = parse_teaching_units(value)
        table_fields.append({"label": LABEL_MAP[key], "value": value})

    return {
        "code": code,
        "title_full": title_full,
        "title_en": title_en,
        "lp": lp,
        "table_fields": table_fields,
    }


def split_module_blocks(text: str) -> list[list[str]]:
    lines = [line.rstrip("\n") for line in text.splitlines()]
    starts = []
    for index, line in enumerate(lines):
        if CODE_RE.match(fix_text(line).strip()):
            starts.append(index)
    blocks = []
    for i, start in enumerate(starts):
        end = starts[i + 1] if i + 1 < len(starts) else len(lines)
        blocks.append(lines[start:end])
    return blocks


def parse_raw_text(text: str) -> dict:
    modules = []
    for block in split_module_blocks(text):
        parsed = parse_block(block)
        if parsed:
            modules.append(parsed)

    existing_codes = {module["code"] for module in modules}
    for code, module in SUPPLEMENTAL_MODULES.items():
        if code not in existing_codes:
            modules.append({"code": code, **module})

    return {
        "studiengang": STUDY_PROGRAM,
        "universität": UNIVERSITY,
        "typ": "Bachelor of Science",
        "dauer_semester": 8,
        "ects_gesamt": 240,
        "module": modules,
    }


def main():
    parser = argparse.ArgumentParser(description="Convert raw IPSP Honours OCR text into planner-compatible JSON.")
    parser.add_argument("input", type=Path, help="Path to the raw OCR text file")
    parser.add_argument("-o", "--output", type=Path, help="Output JSON path")
    parser.add_argument("--in-place", action="store_true", help="Overwrite the input file with generated JSON")
    args = parser.parse_args()

    input_path = args.input
    output_path = args.output or input_path
    if not args.in_place and args.output is None:
        output_path = input_path.with_suffix(".parsed.json")

    raw_text = input_path.read_text(encoding="utf-8")
    if is_probably_json(raw_text):
        print(f"{input_path} is already valid JSON. Nothing to do.")
        return

    parsed = parse_raw_text(raw_text)

    if output_path == input_path:
        backup_path = input_path.with_suffix(".raw.txt")
        if not backup_path.exists():
            backup_path.write_text(raw_text, encoding="utf-8")

    output_path.write_text(json.dumps(parsed, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {len(parsed['module'])} modules to {output_path}")
    if output_path == input_path:
        print(f"Backup saved as {input_path.with_suffix('.raw.txt')}")


if __name__ == "__main__":
    main()
