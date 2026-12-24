#!/usr/bin/env python3
"""Upload a local file anonymously to Buzzheavier and print its public page URL."""

import argparse
import json
from pathlib import Path
from urllib.parse import quote

import requests


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    args = parser.parse_args()
    path = Path(args.file)
    if not path.is_file():
        raise SystemExit(f"File not found: {path}")

    url = "https://w.buzzheavier.com/" + quote(path.name, safe="() ._-")
    with path.open("rb") as stream:
        response = requests.put(
            url,
            data=stream,
            headers={"Content-Type": "application/octet-stream"},
            timeout=(30, 3600),
        )
    if response.status_code not in (200, 201):
        raise SystemExit(f"Buzzheavier upload failed: HTTP {response.status_code}: {response.text[:1000]}")

    try:
        payload = response.json()
        data = payload.get("data", payload)
        file_id = data["id"]
    except (ValueError, KeyError, TypeError):
        raise SystemExit(f"Upload response did not contain a file ID: {response.text[:1000]}")

    result = {
        "id": file_id,
        "name": data.get("name", path.name),
        "size": data.get("size", path.stat().st_size),
        "expiry": data.get("expiry"),
        "sha256": data.get("sha256"),
        "md5": data.get("md5"),
        "page_url": f"https://buzzheavier.com/{file_id}",
    }
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
