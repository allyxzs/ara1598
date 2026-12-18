
"""Community legal clinic planner core."""
DEMO={"capacity":4,"cases":[
 {"id":"C-01","area":"housing","urgency":5,"vulnerability":4,"wait_days":12,"documents":True},
 {"id":"C-02","area":"family","urgency":4,"vulnerability":5,"wait_days":20,"documents":False},
 {"id":"C-03","area":"work","urgency":3,"vulnerability":2,"wait_days":5,"documents":True},
 {"id":"C-04","area":"housing","urgency":5,"vulnerability":5,"wait_days":30,"documents":True},
 {"id":"C-05","area":"consumer","urgency":2,"vulnerability":3,"wait_days":8,"documents":True},
 {"id":"C-06","area":"family","urgency":4,"vulnerability":3,"wait_days":15,"documents":True},
 {"id":"C-07","area":"work","urgency":3,"vulnerability":4,"wait_days":25,"documents":False}]}
def score(c):
 return c["urgency"]*10+c["vulnerability"]*6+min(c["wait_days"],30)+(5 if c.get("documents") else 0)
def analyze(data):
 cap=int(data.get("capacity",4));cases=[{**c,"score":score(c)} for c in data.get("cases",[])]
 cases.sort(key=lambda c:(-c["score"],-c["wait_days"],c["id"]))
 for i,c in enumerate(cases):c["position"]=i+1;c["slot"]=f"S{i+1}" if i<cap else "waitlist"
 by_area={}
 for c in cases:by_area[c["area"]]=by_area.get(c["area"],0)+1
 return {"total":len(cases),"capacity":cap,"scheduled":cases[:cap],"waitlist":cases[cap:],
 "scheduled_count":min(cap,len(cases)),"waitlist_count":max(0,len(cases)-cap),"by_area":dict(sorted(by_area.items())),
 "avg_wait_days":round(sum(c["wait_days"] for c in cases)/len(cases),1) if cases else 0,
 "missing_documents":[c["id"] for c in cases if not c.get("documents")],
 "note":"Triage score is an organizational aid only; a qualified professional must review every case."}
def metrics(r):return [("cases",r["total"]),("scheduled",r["scheduled_count"]),("waitlist",r["waitlist_count"]),("capacity",r["capacity"])]
