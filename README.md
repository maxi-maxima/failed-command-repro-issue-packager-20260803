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
python failed-command-repro-issue-packager-20260803.py examples/failure.txt --github-repo owner/repo --json
python self_check.py
```

## Exit-code capture
Add `--exit-code N` when the failed process exit status is known. The packaged issue body includes the value in the environment block, and JSON output also exposes it as `exit_code` for automation.

## Custom redaction rules
Use repeatable `--redact REGEX` flags for project-specific sensitive values that are not covered by the built-in token/API-key patterns. Each custom match is replaced with `CUSTOM_REDACTED`, and JSON output includes `custom_redaction_rules` so automation can confirm the expected rules were applied.

Commands and explicit `--title` values are redacted with the same built-in and custom patterns before they are embedded in the issue body or draft URL, so `--command "deploy --token=abc123"` and a matching custom title do not leak the token value.

## GitHub issue draft URL

Use `--github-repo OWNER/REPO` to emit a prefilled GitHub new-issue URL without creating the issue. Add `--title` to override the generated title; built-in and custom redaction rules are applied before it enters the URL. JSON output includes `github_issue_url`; text output prints the issue body followed by the draft URL.

## Example
See `examples/` for input files and expected output.

## Roadmap
- Optional authenticated issue creation after explicit confirmation

## License
MIT
