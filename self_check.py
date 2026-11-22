import subprocess, sys, json
from urllib.parse import parse_qs, urlparse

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
assert 'abc123' not in data['issue_body']
assert '- Exit code: 42' in data['issue_body'] and data['exit_code'] == 42
draft = subprocess.run(
    [
        sys.executable,
        'failed-command-repro-issue-packager-20260803.py',
        'examples/failure.txt',
        '--command',
        'deploy --token=abc123',
        '--github-repo',
        'maxi-maxima/example-repo',
        '--json',
    ],
    capture_output=True,
    text=True,
    check=True,
)
draft_data = json.loads(draft.stdout)
assert draft_data['github_issue_url'].startswith('https://github.com/maxi-maxima/example-repo/issues/new?')
assert 'abc123' not in draft_data['github_issue_url']
titled = subprocess.run(
    [
        sys.executable,
        'failed-command-repro-issue-packager-20260803.py',
        'examples/failure.txt',
        '--title',
        'fixture token=abc123 internal-host-42',
        '--redact',
        r'internal-host-[0-9]+',
        '--github-repo',
        'maxi-maxima/example-repo',
        '--json',
    ],
    capture_output=True,
    text=True,
    check=True,
)
titled_data = json.loads(titled.stdout)
titled_query = parse_qs(urlparse(titled_data['github_issue_url']).query)
assert titled_query['title'] == ['fixture token=REDACTED CUSTOM_REDACTED']
assert titled_data['redacted'] is True
empty_title = subprocess.run(
    [
        sys.executable,
        'failed-command-repro-issue-packager-20260803.py',
        'examples/failure.txt',
        '--command',
        'deploy',
        '--title',
        '',
        '--github-repo',
        'maxi-maxima/example-repo',
        '--json',
    ],
    capture_output=True,
    text=True,
    check=True,
)
empty_title_data = json.loads(empty_title.stdout)
empty_title_query = parse_qs(urlparse(empty_title_data['github_issue_url']).query)
assert empty_title_query['title'] == ['Failed command repro: deploy']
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
bad_repo = subprocess.run(
    [
        sys.executable,
        'failed-command-repro-issue-packager-20260803.py',
        'examples/failure.txt',
        '--github-repo',
        'not a repo',
    ],
    capture_output=True,
    text=True,
)
assert bad_repo.returncode == 2
assert 'github repo must be OWNER/REPO' in bad_repo.stderr
print('self-check passed: packaged redacted issue body with exit code')
