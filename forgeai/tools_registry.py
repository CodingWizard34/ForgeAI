from datetime import date
import csv, ast, operator as op
TOOLS={
 "csv_lookup":{"description":"Exact/filter lookup over CSV knowledge","needed_for":["csv","catalogue","inventory","supplier","part"]},
 "calculator":{"description":"Safe arithmetic calculator","needed_for":["calculate","total","cost","price","math"]},
 "weather":{"description":"Public weather lookup placeholder","needed_for":["weather","forecast"]},
 "current_date":{"description":"Return current date","needed_for":["today","current","date","deadline"]},
}
def select_tools(req, docs):
    selected=[]; text=(req.scope+" "+" ".join(req.tool_needs)).lower()
    if any(d["source"].endswith(".csv") for d in docs): selected.append("csv_lookup")
    for name,meta in TOOLS.items():
        if name=="csv_lookup": continue
        if any(k in text for k in meta["needed_for"]): selected.append(name)
    return sorted(set(selected))
