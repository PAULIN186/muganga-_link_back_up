import sqlite3
import sys
p = r"c:\Users\Paulin\all_projects\muganga_link\api_mugangalink\db.sqlite3"
con = sqlite3.connect(p)
cur = con.cursor()
out = []
out.append('Tables:')
for row in cur.execute("SELECT name FROM sqlite_master WHERE type='table';"):
    out.append(' - ' + row[0])

out.append('\nAttempting to read schedules table rows:')
for tname in ('schedules_schedule','apps_schedules_schedule','schedules_schedule'):
    try:
        cur.execute(f"SELECT id, patient_id, doctor_id, start_time, end_time, notes FROM {tname} LIMIT 10")
        rows = cur.fetchall()
        if rows:
            out.append(f"Found rows in {tname}:")
            for r in rows:
                out.append(str(r))
            break
        else:
            out.append(f"No rows in {tname} (or table empty)")
    except Exception as e:
        out.append(f"Could not query {tname}: {e}")

con.close()

with open('scripts/inspect_db_out.txt','w',encoding='utf-8') as f:
    f.write('\n'.join(out))
print('Wrote scripts/inspect_db_out.txt')