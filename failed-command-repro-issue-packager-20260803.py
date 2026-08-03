import argparse, json, re, platform, datetime

PAT = [
    re.compile(r'gho_[A-Za-z0-9_]+'),
    re.compile(r'(?i)(api[_-]?key|token|password)=\S+'),
]


def red(s):
    for p in PAT:
        s = p.sub(lambda m: m.group(1) + '=REDACTED' if m.lastindex else 'REDACTED_TOKEN', s)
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


def main(argv=None):
    ap = argparse.ArgumentParser(description='Package a failed command transcript into a redacted GitHub issue body.')
    ap.add_argument('transcript')
    ap.add_argument('--command', default='unknown')
    ap.add_argument('--exit-code', type=int, help='Exit code returned by the failed command')
    ap.add_argument('--json', action='store_true')
    ns = ap.parse_args(argv)

    original = open(ns.transcript, encoding='utf-8').read()
    text = red(original)
    body = build_issue_body(ns.command, text, ns.exit_code)
    out = {'issue_body': body, 'redacted': text != original, 'exit_code': ns.exit_code}
    print(json.dumps(out, indent=2) if ns.json else body)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
