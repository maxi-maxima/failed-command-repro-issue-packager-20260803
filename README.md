# Failed Command Repro Issue Packager

## Pain solved
A failing terminal command often needs to become a shareable issue, but raw transcripts contain tokens and lack reproducible structure.

## Why now
New CLI issue-report tools are gaining traction because AI agents and humans both need compact, safe failure artifacts.

## Install / run
Requires Python 3.9+. No third-party packages.

```bash
python failed-command-repro-issue-packager-20260803.py --help
python failed-command-repro-issue-packager-20260803.py examples/failure.txt --command "deploy --token=abc123" --exit-code 42
python self_check.py
```

## Exit-code capture
Add `--exit-code N` when the failed process exit status is known. The packaged issue body includes the value in the environment block, and JSON output also exposes it as `exit_code` for automation.

## Example
See `examples/` for input files and expected output.

## Roadmap
- GitHub issue creation mode
- Structured exit-code capture
- Custom redaction rules

## License
MIT
