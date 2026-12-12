import csv
from io import StringIO
data = """id,category,response_minutes,resolution_hours,sla_met
1,auth,10,2,yes
2,billing,35,4,no
3,auth,15,1,yes
4,api,20,3,yes
"""
rows=list(csv.DictReader(StringIO(data)))
n=len(rows)
print("Cases:",n)
print("Mean first response (minutes):",sum(float(r["response_minutes"]) for r in rows)/n)
print("Mean resolution (hours):",sum(float(r["resolution_hours"]) for r in rows)/n)
print("SLA attainment (%):",100*sum(r["sla_met"]=="yes" for r in rows)/n)
# Expected: 4, 20, 2.5, 75.0
# Synthetic closed cases only; not a production dashboard.