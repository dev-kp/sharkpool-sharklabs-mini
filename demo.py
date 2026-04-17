"""Minimal proof-of-API script (no browser CORS). Uses only the public API."""

from urllib.request import urlopen
import json

BASE = "https://public-api.sharkpool.org"


def main() -> None:
    with urlopen(BASE + "/metrics", timeout=30) as r:
        metrics = json.load(r)
    print("GET /metrics\n", json.dumps(metrics, indent=2))

    with urlopen(BASE + "/lst/metrics", timeout=30) as r:
        lst = json.load(r)
    n = len(lst.get("metrics", []))
    print(f"\nGET /lst/metrics ({n} rows, showing first item)\n", json.dumps(lst["metrics"][0], indent=2))


if __name__ == "__main__":
    main()
