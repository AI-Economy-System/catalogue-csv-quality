"""Offline catalogue format checker — private release candidate. No external services."""
import argparse, csv, io, json, re
from pathlib import Path
MODE = "CATALOGUE_CSV_QUALITY"
HEADERS = {"CATALOGUE_CSV_QUALITY": ["sku", "name", "price_pence", "stock"], "QUOTE_CSV_INTAKE": ["supplier", "sku", "unit_price_pence", "minimum_order_units"]}[MODE]
def assess(raw):
    if len(raw)>1048576: raise ValueError("CSV exceeds 1 MiB")
    text=raw.decode("utf-8-sig",errors="strict")
    if "\x00" in text: raise ValueError("NUL is not permitted")
    reader=csv.reader(io.StringIO(text,newline=""),strict=True)
    if next(reader,None)!=HEADERS: raise ValueError("Expected exact headers: "+",".join(HEADERS))
    seen=set(); issues=[]; count=0; skus=set()
    for number,row in enumerate(reader,2):
        count+=1
        if count>1000: raise ValueError("Maximum 1000 rows")
        if len(row)!=len(HEADERS):
            issues.append({"row":number,"field":"row","issue":"WRONG_COLUMN_COUNT"}); continue
        d=dict(zip(HEADERS,row))
        for k,v in d.items():
            if not v.strip(): issues.append({"row":number,"field":k,"issue":"MISSING"})
            elif len(v)>200 or any(not c.isprintable() for c in v): issues.append({"row":number,"field":k,"issue":"INVALID_TEXT"})
        if MODE=="CATALOGUE_CSV_QUALITY":
            key=d["sku"]; nums=("price_pence","stock")
        else:
            key=(d["supplier"],d["sku"]); nums=("unit_price_pence","minimum_order_units"); skus.add(d["sku"])
        if key in seen: issues.append({"row":number,"field":"sku" if MODE=="CATALOGUE_CSV_QUALITY" else "supplier/sku","issue":"DUPLICATE_EXACT_KEY"})
        seen.add(key)
        for k in nums:
            v=d[k]; low=1 if k=="minimum_order_units" else 0
            if not re.fullmatch(r"[0-9]{1,9}",v) or not low<=int(v)<=100000000: issues.append({"row":number,"field":k,"issue":"INVALID_INTEGER_RANGE"})
    if count==0: issues.append({"row":None,"field":"file","issue":"NO_DATA_ROWS"})
    if MODE=="QUOTE_CSV_INTAKE":
        if not 3<=count<=5: issues.append({"row":None,"field":"file","issue":"EXPECTED_3_TO_5_QUOTES"})
        if len(skus)!=1: issues.append({"row":None,"field":"sku","issue":"EXPECTED_SINGLE_SKU"})
    return {"mode":MODE,"rows":count,"issue_count":len(issues),"issues":issues,"scope":"LOCAL_FORMAT_CHECK_ONLY","note":"Checks formatting and exact keys only. Logical CSV record numbers (header = 1). No verification of real-world prices, stock or product accuracy."}
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input",type=Path); parser.add_argument("output",type=Path)
    parser.add_argument("--confirm-local-input",action="store_true",required=True)
    args=parser.parse_args()
    if args.input.resolve()==args.output.resolve(): raise ValueError("Output must not overwrite input")
    if not args.input.is_file(): raise ValueError("Input must be a regular file")
    with args.input.open("rb") as f: raw=f.read(1048577)
    result=assess(raw)
    with args.output.open("x",encoding="utf-8") as f: json.dump(result,f,indent=2,ensure_ascii=True)
    print("REPORT_CREATED",args.output,"ISSUES",result["issue_count"])
if __name__=="__main__": main()
