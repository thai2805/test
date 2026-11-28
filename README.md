# ABB Billiards Wildcard Ranking 2026

Static GitHub Pages-ready tool for:

- Super League: 24 players, 6 groups of 4, 2 wildcard places.
- Pro League: 20 players, 5 groups of 4, 3 wildcard places.
- Ranking by wins, rack differential, racks won, then manual draw at the cutoff.
- Manual score entry, browser persistence, JSON import/export, sample data.

## Challonge integration

This frontend intentionally contains no Challonge credential. A secure sync needs a small serverless endpoint (for example, a GitHub Action or Cloudflare Worker) with `CHALLONGE_API_KEY` stored as a secret. The browser should call only that endpoint.

## Challonge description snippet

`Công cụ xác định cơ thủ nhì bảng xuất sắc nhất (Wildcard): [mở ABB Billiards Wildcard Ranking 2026](YOUR_GITHUB_PAGES_URL)`

Deployment workflow: GitHub Pages via Actions.

## Secure Challonge sync

Add a repository secret named `CHALLONGE_API_KEY` at Settings → Secrets and variables → Actions. The workflow reads both tournaments every 15 minutes:

- `billiard_abb_super_2026`
- `billiard_abb_pro_2026`

The key is never sent to the browser or committed to the repository. If the secret is absent, the site remains available in manual-entry mode.


Sync check: Challonge secret configured.
