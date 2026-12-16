# daily-tech-lab

مختبر تقني يومي **مؤتمت بالكامل** عبر GitHub Actions.
A **fully automated** daily technical lab running on GitHub Actions.

> ⚙️ **Automation notice / تنويه:** the daily commits in this repository are produced by a scheduled workflow
> (`.github/workflows/daily.yml`), not written by hand. They are committed under the owner's identity (sultanamoa).
> التحديثات اليومية هنا تُنشأ آليًا بواسطة سير عمل مجدول، وتُسجَّل بهوية صاحب الحساب.

## What runs every day — 09:17 (Asia/Riyadh)

1. Runs the unit tests for the small security/networking utilities in `lab/` (entropy, CIDR, SHA-256, domain validation, base64url).
2. Publishes the day's technical note (Arabic + English) to `notes/<year>/<mm-dd>.md`, rotating through `data/notes.json`.
3. Updates `reports/latest.md` and appends to `reports/history.csv`.
4. Commits only if files changed.

No paid services, no AI APIs, no external servers. The workflow uses the built-in `GITHUB_TOKEN`, limited to `contents: write` on this repository.

## Control

- Run now: **Actions → Daily lab run → Run workflow**, or `gh workflow run daily.yml -R sultanamoa/daily-tech-lab`
- Pause the schedule: `gh workflow disable daily.yml -R sultanamoa/daily-tech-lab` (re-enable with `enable`)

## Local use

```bash
python3 -m unittest discover -s tests
python3 scripts/daily.py
```

## License

MIT
