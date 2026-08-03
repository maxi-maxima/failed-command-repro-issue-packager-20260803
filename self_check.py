import subprocess,sys,json
r=subprocess.run([sys.executable,'failed-command-repro-issue-packager-20260803.py','examples/failure.txt','--command','deploy --token=abc123','--json'],capture_output=True,text=True,check=True)
data=json.loads(r.stdout); assert 'REDACTED' in data['issue_body'] and 'gho_' not in data['issue_body']
print('self-check passed: packaged redacted issue body')
