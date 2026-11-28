import json, os, urllib.error, urllib.parse, urllib.request

BASE = "https://api.challonge.com/v2.1"
API_KEY = os.environ.get("CHALLONGE_API_KEY", "")
TOURNAMENTS = {"S": "billiard_abb_super_2026", "A": "billiard_abb_pro_2026"}

def get(path):
    common = {
        "Accept": "application/json",
        "Content-Type": "application/vnd.api+json",
        "User-Agent": "ABB-Billiards-Wildcard-Ranking/2026",
    }
    attempts = [
        {**common, "Authorization-Type": "v1", "Authorization": API_KEY},
        {**common, "Authorization": f"Bearer {API_KEY}"},
    ]
    last = None
    for headers in attempts:
        try:
            with urllib.request.urlopen(urllib.request.Request(BASE + path, headers=headers), timeout=30) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            last = error
            if error.code not in (401, 403):
                raise
    detail = last.read().decode("utf-8", "replace") if last else "unknown error"
    raise RuntimeError(f"Challonge API rejected the credential ({last.code}): {detail[:500]}")

def records(payload):
    return payload.get("data", []) if isinstance(payload, dict) else []

def attrs(record):
    return record.get("attributes", {})

def sync(slug):
    enc = urllib.parse.quote(slug, safe="")
    participants = records(get(f"/tournaments/{enc}/participants.json?per_page=100"))
    matches = records(get(f"/tournaments/{enc}/matches.json?state=all&per_page=200"))
    names = {str(p.get("id")): attrs(p).get("name", "") for p in participants}
    output = []
    for match in matches:
        a = attrs(match)
        p1 = names.get(str(a.get("player1_id")), "")
        p2 = names.get(str(a.get("player2_id")), "")
        if not p1 or not p2:
            continue
        output.append({
            "id": match.get("id"),
            "group_id": a.get("group_id"),
            "state": a.get("state"),
            "player1": p1,
            "player2": p2,
            "scores_csv": a.get("scores_csv", ""),
        })
    return {"tournament": slug, "participants": list(names.values()), "matches": output}

if not API_KEY:
    raise SystemExit("CHALLONGE_API_KEY is not set")

result = {"generated_at": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat(), "tournaments": {}}
for league, slug in TOURNAMENTS.items():
    result["tournaments"][league] = sync(slug)
with open("challonge-data.json", "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=2)
print("Synced", ", ".join(TOURNAMENTS.values()))
