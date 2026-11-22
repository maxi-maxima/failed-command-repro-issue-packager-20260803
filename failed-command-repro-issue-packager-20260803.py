import argparse, json, re, platform, datetime
from urllib.parse import urlencode

PAT = [
    re.compile(r'gho_[A-Za-z0-9_]+'),
    re.compile(r'(?i)(api[_-]?key|token|password)=\S+'),
]


def compile_custom_patterns(patterns):
    compiled = []
    for pattern in patterns:
        try:
            compiled.append(re.compile(pattern))
        except re.error as exc:
            raise argparse.ArgumentTypeError(f'invalid redaction regex {pattern!r}: {exc}') from exc
    return compiled


def red(s, extra_patterns=None):
    for p in PAT:
        s = p.sub(lambda m: m.group(1) + '=REDACTED' if m.lastindex else 'REDACTED_TOKEN', s)
    for p in extra_patterns or []:
        s = p.sub('CUSTOM_REDACTED', s)
    return s


def build_issue_body(command, transcript, exit_code=None, packaged_date=None):
    packaged_date = packaged_date or datetime.date.today().isoformat()
    exit_line = f"\n- Exit code: {exit_code}" if exit_code is not None else ''
    return (
        f"## Failed command\n`{command}`\n\n"
        f"## Environment\n- OS: {platform.system()} {platform.release()}{exit_line}\n"
        f"- Packaged: {packaged_date}\n\n"
        f"## Redacted transcript\n```text\n{transcript.strip()}\n```\n\n"
        "## Reproduction steps\n"
        "1. Run the command above.\n"
        "2. Compare output with the transcript.\n"
    )


def issue_title(command):
    clean = ' '.join(command.split()) or 'unknown command'
    if len(clean) > 72:
        clean = clean[:69].rstrip() + '...'
    return f'Failed command repro: {clean}'


def github_issue_url(repo, title, body):
    repo = repo.strip().removeprefix('https://github.com/').strip('/')
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repo):
        raise argparse.ArgumentTypeError('github repo must be OWNER/REPO or https://github.com/OWNER/REPO')
    return f"https://github.com/{repo}/issues/new?{urlencode({'title': title, 'body': body})}"


def main(argv=None):
    ap = argparse.ArgumentParser(description='Package a failed command transcript into a redacted GitHub issue body.')
    ap.add_argument('transcript')
    ap.add_argument('--command', default='unknown')
    ap.add_argument('--exit-code', type=int, help='Exit code returned by the failed command')
    ap.add_argument('--redact', action='append', default=[], metavar='REGEX', help='Additional regex to redact from the transcript')
    ap.add_argument('--github-repo', help='Emit a prefilled GitHub new-issue URL for OWNER/REPO without creating it')
    ap.add_argument('--title', help='Title to use with --github-repo; defaults to the redacted command')
    ap.add_argument('--json', action='store_true')
    ns = ap.parse_args(argv)

    original = open(ns.transcript, encoding='utf-8').read()
    try:
        extra_patterns = compile_custom_patterns(ns.redact)
    except argparse.ArgumentTypeError as exc:
        ap.error(str(exc))
    text = red(original, extra_patterns)
    command = red(ns.command, extra_patterns)
    body = build_issue_body(command, text, ns.exit_code)
    title = red(ns.title, extra_patterns) if ns.title else issue_title(command)
    title_redacted = bool(ns.title) and title != ns.title
    out = {'issue_body': body, 'redacted': text != original or command != ns.command or title_redacted, 'exit_code': ns.exit_code, 'custom_redaction_rules': len(extra_patterns)}
    if ns.github_repo:
        try:
            out['github_issue_url'] = github_issue_url(ns.github_repo, title, body)
        except argparse.ArgumentTypeError as exc:
            ap.error(str(exc))
    if ns.json:
        print(json.dumps(out, indent=2))
    else:
        print(body)
        if ns.github_repo:
            print(f"\nGitHub issue draft: {out['github_issue_url']}")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
