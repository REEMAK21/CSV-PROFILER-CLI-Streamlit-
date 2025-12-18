from __future__ import annotations
from csv import DictReader
from pathlib import Path



def read_csv_rows(path: str|Path)-> list[dict[str, str]]:
    """Read a CSV as a list of rows (each row is a dict of strings)."""
    if not path.exists():
       raise FileNotFoundError (f"csv not found : {path} ")
    
    with path.open(newline="",encoding='utf-8')as f:
         reader=DictReader(f)
         rows = list(reader)
    if not rows:
       raise ValueError (f"csv has no rows")
    return rows

    
    