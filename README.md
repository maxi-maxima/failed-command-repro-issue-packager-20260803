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
python failed-command-repro-issue-packager-20260803.py examples/failure.txt --redact "internal-host-[0-9]+"
python self_check.py
```

## Exit-code capture
Add `--exit-code N` when the failed process exit status is known. The packaged issue body includes the value in the environment block, and JSON output also exposes it as `exit_code` for automation.

## Custom redaction rules
Use repeatable `--redact REGEX` flags for project-specific sensitive values that are not covered by the built-in token/API-key patterns. Each custom match is replaced with `CUSTOM_REDACTED`, and JSON output includes `custom_redaction_rules` so automation can confirm the expected rules were applied.

## Example
See `examples/` for input files and expected output.

## Roadmap
- GitHub issue creation mode

## License
MIT
