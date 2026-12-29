import csv, random, json, pathlib
from datetime import date,timedelta
p=pathlib.Path(__file__).parent
random.seed(42)
rows=[]
for i in range(600):
 team=random.choice(['Billing','Technical','Accounts']); priority=random.choice(['High','Normal']); target=4 if priority=='High' else 24
 hours=round(random.uniform(.5,target*(1.8 if team=='Technical' else 1.15)),2)
 rows.append(dict(ticket_id=i+1,opened=str(date(2026,9,1)+timedelta(days=random.randrange(90))),team=team,priority=priority,resolution_hours=hours,target_hours=target))
with (p/'tickets.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
(p/'data.js').write_text('const tickets = '+json.dumps(rows)+';')
