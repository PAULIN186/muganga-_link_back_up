import json
from urllib import request, error

url = 'http://127.0.0.1:8000/api/appointment/'
data = {
    'start_time': '2026-06-06T12:00:00Z',
    'end_time': '2026-06-06T12:30:00Z',
    'notes': 'automated test',
    'patient': 1,
    'doctor': 1
}
req = request.Request(url, data=json.dumps(data).encode('utf-8'), headers={'Content-Type': 'application/json'})
try:
    with request.urlopen(req, timeout=10) as resp:
        body = resp.read().decode('utf-8')
        status = resp.status
except error.HTTPError as e:
    status = e.code
    body = e.read().decode('utf-8')
except Exception as e:
    status = 'ERR'
    body = str(e)

with open('scripts/create_appointment_out.txt','w',encoding='utf-8') as f:
    f.write(f'STATUS: {status}\n')
    f.write(body)
print('Wrote scripts/create_appointment_out.txt')
