from __future__ import annotations
from pathlib import Path
import json

from datetime import datetime




def w_json(report:dict , path: str |Path)->None:
    path=Path(path)
    path.parent.mkdir(exist_ok=True)
    with path.open("w",encoding='utf-8') as f:
        json.dump(report, f,indent=2)





def write_markdown(report: dict, path: str | Path) -> None:
    path = Path(path)
    path.parent.mkdir(exist_ok=True)

    lines = []
    lines.append("CSV Profile Report\n")
    lines.append(f"- Rows: {report['rows']}\n")
    lines.append(f"- Columns: {len(report['columns'])}\n\n")
    lines.append("| Column | Missing |\n")
    lines.append("|--------|--------|\n")
    for col, stats in report["columns"].items():
        lines.append(f"| {col} | {stats['missing']} |\n")

    with path.open("w", encoding="utf-8") as f:
        f.writelines(lines)

    



def render_markdown(report: dict) -> str:

    lines: list[str] =[]

    lines.append(f"# CSV Profiling Report\n")
    lines.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}\n")

    lines.append("## Summary\n")

    lines.append(f"- Rows:**{report['n_rows']}**")

    lines.append(f"- Columns:**{report['n_cols']}**\n")


    lines.append("## Columns\n")
    lines.append("| name | type | missing | missing_pct | unique |")
    lines.append("|---|---:|---:|---:|---:|")
    columns_result = report['columns']
    for c in columns_result :
        lines.append(f"{c['name']}|{c['type']}|{c['missing']}|{c['missing_percentge']}|{c['unique']}")

    lines.append("\n## Notes\n")

    lines.append("- Missing values are: `''`, `na`, `n/a`, `null`, `none`, `nan` (case-insensitive)")

    return"\n".join(lines)





