import argparse,json,re,platform,datetime
PAT=[re.compile(r'gho_[A-Za-z0-9_]+'),re.compile(r'(?i)(api[_-]?key|token|password)=\S+')]
def red(s):
 for p in PAT: s=p.sub(lambda m: m.group(1)+'=REDACTED' if m.lastindex else 'REDACTED_TOKEN',s)
 return s
def main(argv=None):
 ap=argparse.ArgumentParser(description='Package a failed command transcript into a redacted GitHub issue body.')
 ap.add_argument('transcript'); ap.add_argument('--command',default='unknown'); ap.add_argument('--json',action='store_true'); ns=ap.parse_args(argv)
 text=red(open(ns.transcript,encoding='utf-8').read())
 body=f"## Failed command\n`{ns.command}`\n\n## Environment\n- OS: {platform.system()} {platform.release()}\n- Packaged: {datetime.date.today().isoformat()}\n\n## Redacted transcript\n```text\n{text.strip()}\n```\n\n## Reproduction steps\n1. Run the command above.\n2. Compare output with the transcript.\n"
 out={'issue_body':body,'redacted': text!=open(ns.transcript,encoding='utf-8').read()}
 print(json.dumps(out,indent=2) if ns.json else body)
 return 0
if __name__=='__main__': raise SystemExit(main())
