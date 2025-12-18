
def basic_profile(rows: list[dict[str, str]]) -> dict:
    """compute row count, column names and missing values per column."""
    if not rows:
        return{"row":0, "columns":{}}
    
    columns=list(rows[0].keys())
    
    report={"rows":len(rows), "columns":{}}
     
    for c in columns:
        missing=sum(1 for row in rows if not row.get(c,"").strip())
        report["columns"][c] = {"missing":missing}
    return report





    def text_stats(values:list[str] , top_k: int=5)-> dict:
            
            usable=[]
            for v in values:
                if not is_missing(v):
                    usable.append(v)
            missing=len(values)-len(usable)
            
            counts:dict[str, int] = {}
            for v in usable:
             counts[v] = counts.get(v, 0) + 1

            top_items = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:top_k]
            top = [{"value": v, "count": c} for v, c in top_items]

            return {
            "count": len(usable),
            "missing": missing,
            "top": top
            }


def is_missing(value: str | None ) -> bool:
    """
    Compatible with single strings or list of strings.
    """
    missing_flag = {"", "na", "n/a", "null", "none", "nan"}

    if value is None:
        return True

    return  value.strip().casefold() in missing_flag

    


def try_float(value: str) -> float | None:
    """Return a float(value) or None if it fails"""
    try:
        return float(value)
    
    except (ValueError , TypeError):
        return None

def infer_type(value:list[str] )->str:
 if not value:
     return "text"
 
 for v in value:
     if is_missing(v)==True:
        continue
     if try_float(v) == None:
        return "text"

    
 return"number"

#day2----task3
def numeric_stats(values: list[str]) -> dict:
    usable=[v for v in values if not is_missing(v)]
    nums=[try_float(v) for v in usable]
    
    count=len(nums)
    unique=len(set(nums))
    minmum=min(nums)
    maxiumim=max(nums)
    mean=sum(nums)/count

    return{"count": count ,"unique":unique,"minimum":minmum, "maximum":maxiumim,"mean":mean}
    
     
    
def column_values(rows:list[dict[str,str]], col:str)->list[str]:
    list_output=[]
    for row in rows :
        list_output.append(row.get(col,""))
    return list_output





def profile_rows(rows: list[dict[str, str]]) -> dict:

    n_rows = len(rows)
    n_column = len(rows[0].keys())
    columns = rows[0].keys()
    col_profiles = []

    for c in columns:
        values = []
        for r in rows:
            values.append(r.get(c, ""))

        usable=[]
        for v in values :
            if not is_missing(v):
                usable.append(v)

        missing = len(values) - len(usable)
        inferred = infer_type(values)
        unique =len(set(usable))
        
        profile = {
            "name": c,
            "type": inferred,
            "missing": missing,
            "missing_percentge": missing * 100.0 / n_rows if n_rows else 0.0,
            "unique": unique,
        }

        if inferred == "number":
            numbers = []
            for v in usable:
                num = try_float(v)
                if num is not None:
                    numbers.append(num)

            if numbers:
                profile["min"] = min(numbers)
                profile["max"] = max(numbers)
                profile["mean"] = sum(numbers) / len(numbers)

        col_profiles.append(profile)

    return {
        "n_rows": n_rows,
        "n_cols": n_column,
        "columns": col_profiles
    }











       
        
           
        
           
        




      







