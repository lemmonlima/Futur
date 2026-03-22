"""
Generate modulos.md from biologie-bachelor.json (same table format as physics IPSP).
Uses Biologie field names: Modulform, Empfohlen für, Modulturnus, Prüfungsleistungen.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parent
JSON_PATH = ROOT / "biologie-bachelor.json"
MD_PATH = ROOT / "modulos.md"


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def find_field(table_fields: Iterable[dict[str, Any]], label: str) -> Any | None:
    for f in table_fields:
        if f.get("label") == label:
            return f.get("value")
    return None


def modulform_to_type(value: Any) -> str:
    """Map Modulform (Pflicht/Wahlpflicht) to compulsory/elective."""
    if value is None:
        return "elective"
    s = str(value).strip().lower()
    if "pflicht" in s and "wahl" not in s:
        return "compulsory"
    return "elective"


def lp_from_arbeitsaufwand(value: Any) -> str:
    """Extract LP from Arbeitsaufwand e.g. '5 LP = 150 Arbeitsstunden'."""
    if value is None:
        return ""
    s = str(value)
    m = re.search(r"(\d+)\s*LP", s)
    return m.group(1) if m else ""


def classify_turnus(text: str) -> str:
    """Devuelve WS, SS o '' a partir del texto de Modulturnus."""
    if not text:
        return ""
    t = text.lower()
    if "wintersemester" in t:
        return "WS"
    if "sommersemester" in t:
        return "SS"
    return ""


def flatten(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        parts = []
        for v in value:
            if isinstance(v, dict):
                parts.append(json.dumps(v, ensure_ascii=False))
            else:
                parts.append(str(v).replace("\n", " "))
        return " | ".join(parts).strip()
    return str(value).replace("\n", " ").strip()


def escape_cell(text: str) -> str:
    return text.replace("|", "\\|")


def generate_markdown() -> None:
    data = load_json(JSON_PATH)
    modules: list[dict[str, Any]] = data.get("module") or []
    modules_sorted = sorted(modules, key=lambda m: (m.get("code") or "").upper())

    header = data.get("studiengang", "B.Sc. Biologie").strip()

    lines = [
        f"# {header} – Módulos (Bachelor)",
        "",
        "| Código | Nombre | LP | Tipo | Semestre recomendado | Oferta (Modulturnus) | WS/SS | Examinations & pre-exam requirements |",
        "|--------|--------|----|------|----------------------|-----------------------|-------|----------------------------------------|",
    ]

    for m in modules_sorted:
        code = escape_cell(str(m.get("code") or ""))
        title = escape_cell(str(m.get("title_full") or ""))

        table_fields = m.get("table_fields") or []
        arbeit = find_field(table_fields, "Arbeitsaufwand")
        lp = escape_cell(lp_from_arbeitsaufwand(arbeit))

        modulform = find_field(table_fields, "Modulform")
        module_type = escape_cell(modulform_to_type(modulform))

        recommended = escape_cell(flatten(find_field(table_fields, "Empfohlen für")))
        turnus_raw = flatten(find_field(table_fields, "Modulturnus"))
        turnus = escape_cell(turnus_raw)
        season = escape_cell(classify_turnus(turnus_raw))

        pruef = find_field(table_fields, "Prüfungsleistungen")
        exams = escape_cell(flatten(pruef))

        lines.append(f"| {code} | {title} | {lp} | {module_type} | {recommended} | {turnus} | {season} | {exams} |")

    MD_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {len(modules_sorted)} modules -> {MD_PATH}")


if __name__ == "__main__":
    generate_markdown()
