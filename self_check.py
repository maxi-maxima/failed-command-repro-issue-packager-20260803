import subprocess, sys, json

r = subprocess.run(
    [
        sys.executable,
        'failed-command-repro-issue-packager-20260803.py',
        'examples/failure.txt',
        '--command',
        'deploy --token=abc123',
        '--exit-code',
        '42',
        '--json',
    ],
    capture_output=True,
    text=True,
    check=True,
)
data = json.loads(r.stdout)
assert 'REDACTED' in data['issue_body'] and 'gho_' not in data['issue_body']
assert '- Exit code: 42' in data['issue_body'] and data['exit_code'] == 42
custom = subprocess.run(
    [
        sys.executable,
        'failed-command-repro-issue-packager-20260803.py',
        'examples/failure.txt',
        '--command',
        'deploy',
        '--redact',
        r'request failed',
        '--json',
    ],
    capture_output=True,
    text=True,
    check=True,
)
custom_data = json.loads(custom.stdout)
assert 'CUSTOM_REDACTED' in custom_data['issue_body']
assert custom_data['custom_redaction_rules'] == 1
invalid = subprocess.run(
    [
        sys.executable,
        'failed-command-repro-issue-packager-20260803.py',
        'examples/failure.txt',
        '--redact',
        '[',
    ],
    capture_output=True,
    text=True,
)
assert invalid.returncode == 2
assert 'invalid redaction regex' in invalid.stderr
print('self-check passed: packaged redacted issue body with exit code')
