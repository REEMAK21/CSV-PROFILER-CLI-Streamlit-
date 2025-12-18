
import typer 
import time 

import json
from pathlib import Path

from .io import read_csv_rows
from .profiling import profile_rows

from .render import render_markdown , w_json

app=typer.Typer()
@app.command (help="profile a csv file file and write json + markdown")

def profile(
    input_path:Path = typer.Argument(..., help="Input CSV file"),
    out_dir:Path = typer.Option(Path("outputs"), "--out-dir", help="Output folder"),
    report_name:str = typer.Option("report", "--report-name", help="Base name for outputs"),
    preview:bool = typer.Option(False, "--preview", help="Print a short summary"),
):
 
  


    out_dir.mkdir(parents=True, exist_ok=True)

    rows = read_csv_rows(input_path)

    profile_data = profile_rows(rows)          
    report_md = render_markdown(profile_data)  

    json_file = out_dir / f"{report_name}.json"
    md_file = out_dir / f"{report_name}.md"

    
    with json_file.open("w", encoding="utf-8") as f:
        json.dump(profile_data, f, indent=2)

    
    with md_file.open("w", encoding="utf-8") as f:
        f.write(report_md)

   
    if preview:
        typer.echo(report_md)


if __name__=="__main__":
    app()














