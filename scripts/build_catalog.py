#!/usr/bin/env python3
"""Merge the plugin manifests listed in a list file into one catalog manifest.

Usage: build_catalog.py [LIST OUTPUT]   (default: plugins.txt manifest.json)

- A source that can't be fetched or parsed falls back to its last good copy in
  cache/, so a GitHub hiccup never removes a plugin from the catalog.
- Versions that are new to the catalog have their zip downloaded and its MD5
  checked against the manifest. A mismatch drops that version and fails the run.
- Plugins with no versions are left out.
- Plugins listed in images.json get their imageUrl set to that file in images/.
Exit code 1 means something needs attention; manifest.json is still written.
"""
import hashlib, json, re, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "cache"
LIST = ROOT / (sys.argv[1] if len(sys.argv) > 2 else "plugins.txt")
OUT = ROOT / (sys.argv[2] if len(sys.argv) > 2 else "manifest.json")
UA = {"User-Agent": "jellyfin-plugin-catalog"}
IMAGES = ROOT / "images.json"
IMAGE_BASE = "https://raw.githubusercontent.com/kylerobi/jellyfin-plugin-repo/main/images/"
problems = []


def fetch(url, timeout=60):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        return r.read()


def slug(url):
    return re.sub(r"[^A-Za-z0-9]+", "_", url.split("://", 1)[-1]).strip("_")[:150] + ".json"


def load_source(url):
    cache = CACHE / slug(url)
    try:
        data = json.loads(fetch(url))
        if not isinstance(data, list):
            raise ValueError("manifest is not a JSON array")
        for p in data:
            if not p.get("guid") or not isinstance(p.get("versions"), list):
                raise ValueError("plugin entry missing guid or versions")
        CACHE.mkdir(exist_ok=True)
        cache.write_text(json.dumps(data, indent=2) + "\n")
        return data
    except Exception as e:
        problems.append(f"{url}: {e}")
        if cache.exists():
            print(f"::warning::{url} failed ({e}); using cached copy")
            return json.loads(cache.read_text())
        print(f"::error::{url} failed ({e}) and has no cached copy")
        return []


def vkey(v):
    return tuple(int(x) if x.isdigit() else 0 for x in str(v.get("version", "0")).split("."))


def main():
    urls = [l.strip() for l in LIST.read_text().splitlines()
            if l.strip() and not l.strip().startswith("#")]

    previous = {}
    if OUT.exists():
        for p in json.loads(OUT.read_text()):
            for v in p.get("versions", []):
                previous[(p["guid"].lower(), v.get("sourceUrl"))] = v.get("checksum", "").lower()

    plugins = {}
    for url in urls:
        for p in load_source(url):
            guid = p["guid"].lower()
            if guid in plugins:
                problems.append(f"{url}: GUID {p['guid']} also listed by another source; merging versions")
                merged = plugins[guid]
                seen = {v["version"] for v in merged["versions"]}
                merged["versions"] += [v for v in p["versions"] if v["version"] not in seen]
            else:
                plugins[guid] = dict(p, versions=list(p["versions"]))

    images = {}
    if IMAGES.exists():
        images = {k.lower(): v for k, v in json.loads(IMAGES.read_text()).items() if not k.startswith("_")}
        for name in images.values():
            if not (ROOT / "images" / name).is_file():
                problems.append(f"images.json: images/{name} doesn't exist")

    catalog = []
    for guid, p in plugins.items():
        if guid in images and (ROOT / "images" / images[guid]).is_file():
            p["imageUrl"] = IMAGE_BASE + images[guid]
        good = []
        for v in p["versions"]:
            src, sum_ = v.get("sourceUrl"), (v.get("checksum") or "").lower()
            if not src or not sum_ or not v.get("targetAbi"):
                problems.append(f"{p['name']} {v.get('version')}: missing sourceUrl, checksum or targetAbi; skipped")
                continue
            if previous.get((guid, src)) != sum_:  # new or changed: verify the zip
                try:
                    actual = hashlib.md5(fetch(src, 300)).hexdigest()
                except Exception as e:
                    problems.append(f"{p['name']} {v['version']}: can't download zip ({e}); skipped")
                    continue
                if actual != sum_:
                    problems.append(f"{p['name']} {v['version']}: checksum {actual} != manifest {sum_}; skipped")
                    continue
                print(f"verified {p['name']} {v['version']}")
            good.append(v)
        if good:
            good.sort(key=vkey, reverse=True)
            catalog.append(dict(p, versions=good))
    catalog.sort(key=lambda p: p["name"].lower())

    OUT.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n")
    print(f"{OUT.name}: {len(catalog)} plugins, {sum(len(p['versions']) for p in catalog)} versions")
    for msg in problems:
        print(f"::warning::{msg}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
