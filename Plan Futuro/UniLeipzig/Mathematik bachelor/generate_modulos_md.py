"""
Generate modulos.md from mathematik-parsed.json (same table format as physics IPSP).
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parent
JSON_PATH = ROOT / "mathematik-parsed.json"
MD_PATH = ROOT / "modulos.md"


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def find_field(table_fields: Iterable[dict[str, Any]], label: str) -> Any | None:
    for f in table_fields:
        if f.get("label") == label:
            return f.get("value")
    return None


def find_examinations(table_fields: Iterable[dict[str, Any]]) -> Any | None:
    for f in table_fields:
        name = f.get("label") or ""
        if "Examinations" in name and "pre-examination" in name:
            return f.get("value")
    return None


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
        parts = [str(v).replace("\n", " ") if not isinstance(v, dict) else json.dumps(v, ensure_ascii=False) for v in value]
        return " | ".join(parts).strip()
    return str(value).replace("\n", " ").strip()


def escape_cell(text: str) -> str:
    return text.replace("|", "\\|")


def generate_markdown() -> None:
    data = load_json(JSON_PATH)
    modules: list[dict[str, Any]] = data.get("module") or []
    modules_sorted = sorted(modules, key=lambda m: (m.get("code") or "").upper())

    header = data.get("studiengang", "B.Sc. Mathematik").strip()

    lines = [
        f"# {header} – Módulos (Bachelor)",
        "",
        "| Código | Nombre | LP | Tipo | Semestre recomendado | Oferta (Modulturnus) | WS/SS | Examinations & pre-exam requirements |",
        "|--------|--------|----|------|----------------------|-----------------------|-------|----------------------------------------|",
    ]

    for m in modules_sorted:
        code = escape_cell(str(m.get("code") or ""))
        title = escape_cell(str(m.get("title_full") or ""))
        lp_val = m.get("lp")
        lp = escape_cell(str(lp_val) if lp_val is not None else "")

        table_fields = m.get("table_fields") or []
        module_type = escape_cell(flatten(find_field(table_fields, "Module type")))
        recommended = escape_cell(flatten(find_field(table_fields, "Recommended for")))
        turnus_raw = flatten(find_field(table_fields, "Module availability"))
        turnus = escape_cell(turnus_raw)
        season = escape_cell(classify_turnus(turnus_raw))
        exams = escape_cell(flatten(find_examinations(table_fields)))

        lines.append(f"| {code} | {title} | {lp} | {module_type} | {recommended} | {turnus} | {season} | {exams} |")

    MD_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {len(modules_sorted)} modules -> {MD_PATH}")


if __name__ == "__main__":
    generate_markdown()
