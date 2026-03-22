from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parent
JSON_PATH = ROOT / "physics-ipsp-master-from-md.json"
MD_PATH = ROOT / "modulos.md"


def load_master_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def lookup_field(fields: Iterable[dict[str, Any]], label: str) -> Any | None:
    for entry in fields:
        if entry.get("label") == label:
            return entry.get("value")
    return None


def lookup_exams(fields: Iterable[dict[str, Any]]) -> Any | None:
    for entry in fields:
        text = entry.get("label") or ""
        if "Examinations" in text and "pre-examination" in text:
            return entry.get("value")
    return None


def semester_type_from_turnus(turnus: str) -> str:
    """Interpreta el texto de Modulturnus como WS/SS/WS+SS o vacío."""
    if not turnus:
        return ""
    t = turnus.lower()
    has_ws = "wintersemester" in t
    has_ss = "sommersemester" in t
    if has_ws and has_ss:
        return "WS+SS"
    if has_ws:
        return "WS"
    if has_ss:
        return "SS"
    return ""


def to_one_line(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        parts: list[str] = []
        for v in value:
            if isinstance(v, dict):
                parts.append(json.dumps(v, ensure_ascii=False))
            else:
                parts.append(str(v))
        return " | ".join(parts).replace("\n", " ").strip()
    return str(value).replace("\n", " ").strip()


def safe(text: str) -> str:
    return text.replace("|", "\\|")


def build_master_markdown() -> None:
    data = load_master_json(JSON_PATH)
    modules: list[dict[str, Any]] = data.get("module") or data.get("modules") or []
    ordered = sorted(modules, key=lambda m: (m.get("code") or "").upper())

    header = data.get("studiengang", "M.Sc. IPSP").strip()

    out: list[str] = []
    out.append(f"# {header} – Módulos (Master)")
    out.append("")
    out.append("| Código | Nombre | LP | Tipo | Semestre recomendado | Oferta (Modulturnus) | WS/SS | Examinations & pre-exam requirements |")
    out.append("|--------|--------|----|------|----------------------|-----------------------|-------|----------------------------------------|")

    for module in ordered:
        code = safe(str(module.get("code") or ""))
        title = safe(str(module.get("title_full") or ""))
        lp_val = module.get("lp")
        lp = safe(str(lp_val) if lp_val is not None else "")

        fields = module.get("table_fields") or []
        module_type = safe(to_one_line(lookup_field(fields, "Module type")))
        recommended = safe(to_one_line(lookup_field(fields, "Recommended for")))
        turnus_text = to_one_line(lookup_field(fields, "Module availability"))
        turnus = safe(turnus_text)
        season = safe(semester_type_from_turnus(turnus_text))
        exams = safe(to_one_line(lookup_exams(fields)))

        out.append(
            f"| {code} | {title} | {lp} | {module_type} | {recommended} | {turnus} | {season} | {exams} |"
        )

    MD_PATH.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Wrote {len(ordered)} master modules -> {MD_PATH}")


if __name__ == "__main__":
    build_master_markdown()

