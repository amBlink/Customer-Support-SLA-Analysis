import csv,sqlite3,pathlib
p=pathlib.Path(__file__).parent
with (p/'tickets.csv').open() as f: rows=list(csv.DictReader(f))
c=sqlite3.connect(':memory:');c.executescript((p/'schema.sql').read_text());c.executemany('INSERT INTO tickets VALUES (?,?,?,?,?,?)',[tuple(r.values()) for r in rows]); results=c.execute((p/'queries.sql').read_text()).fetchall()
assert sum(r[1] for r in results)==len(rows)==600
met=sum(float(r['resolution_hours'])<=float(r['target_hours']) for r in rows)
assert sum(r[3] for r in results)==met
print('Overall:',len(rows),met,round(100*met/len(rows),2));print(*results,sep='\n')
