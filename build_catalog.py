#!/usr/bin/env python3
"""Generate catalog.json, plugin_hashes.txt, and deterministic data.tar.gz bundles
for every <TITLEID>/<ModFolder> in SmackdModLoader-mods.
"""
from __future__ import annotations

import gzip
import hashlib
import io
import json
import os
import re
import tarfile
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW_BASE = "https://raw.githubusercontent.com/BlowGuardian/SmackdModLoader-mods/main"

TITLE_ALIASES = {
    "CUSA00419": ["CUSA00419", "CUSA00411", "CUSA00880"],
    "CUSA00411": ["CUSA00419", "CUSA00411", "CUSA00880"],
    "CUSA00880": ["CUSA00419", "CUSA00411", "CUSA00880"],
    "CUSA07022": ["CUSA07022", "CUSA07669"],
    "CUSA07669": ["CUSA07022", "CUSA07669"],
}

TITLE_NAMES = {
    "CUSA00419": "Grand Theft Auto V",
    "CUSA00411": "Grand Theft Auto V",
    "CUSA00880": "Grand Theft Auto V",
    "CUSA07022": "Fortnite",
    "CUSA07669": "Fortnite",
    "CUSA59864": "ONE MAP",
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().lower()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest().lower()


def raw_url(rel_path: Path) -> str:
    parts = [urllib.parse.quote(p, safe="") for p in rel_path.as_posix().split("/")]
    return f"{RAW_BASE}/" + "/".join(parts)


def parse_meta_ini(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    if not path.is_file():
        return out
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith(";") or line.startswith("#") or line.startswith("["):
            continue
        if "=" not in line:
            continue
        k, v = line.split("=", 1)
        k = k.strip().lower()
        v = v.strip()
        if len(v) >= 2 and v[0] == '"' and v[-1] == '"':
            v = v[1:-1]
        if v:
            out[k] = v
    return out


def build_deterministic_targz(data_dir: Path, out_path: Path) -> tuple[str, int]:
    buf = io.BytesIO()
    files = sorted(p for p in data_dir.rglob("*") if p.is_file())
    with gzip.GzipFile(fileobj=buf, mode="wb", mtime=0) as gz:
        with tarfile.open(fileobj=gz, mode="w", format=tarfile.USTAR_FORMAT) as tf:
            for f in files:
                rel = f.relative_to(data_dir).as_posix()
                payload = f.read_bytes()
                ti = tarfile.TarInfo(name=rel)
                ti.size = len(payload)
                ti.mtime = 0
                ti.mode = 0o666
                ti.uid = 0
                ti.gid = 0
                ti.uname = "root"
                ti.gname = "root"
                tf.addfile(ti, io.BytesIO(payload))
    gz_bytes = buf.getvalue()
    if not out_path.is_file() or out_path.read_bytes() != gz_bytes:
        out_path.write_bytes(gz_bytes)
    return sha256_bytes(gz_bytes), len(gz_bytes)


def main() -> None:
    title_dirs = sorted(
        d for d in ROOT.iterdir() if d.is_dir() and re.fullmatch(r"[A-Z]{4}\d{5}", d.name)
    )
    mods_out = []
    plugin_hashes: dict[str, str] = {}

    for tdir in title_dirs:
        tid = tdir.name
        aliases = TITLE_ALIASES.get(tid, [tid])
        for mdir in sorted(d for d in tdir.iterdir() if d.is_dir() and not d.name.startswith(".")):
            plugins = sorted(
                [p for p in mdir.iterdir() if p.is_file() and p.suffix.lower() in (".sprx", ".prx")],
                key=lambda p: (0 if p.suffix.lower() == ".sprx" else 1, p.name.lower()),
            )
            if not plugins:
                continue
            plugin = plugins[0]
            p_sha = sha256_file(plugin)
            p_size = plugin.stat().st_size
            plugin_hashes[plugin.name] = p_sha

            meta = parse_meta_ini(mdir / "meta.ini")
            ver_txt = ""
            if (mdir / "version.txt").is_file():
                ver_txt = (mdir / "version.txt").read_text(encoding="utf-8", errors="replace").splitlines()[0].strip()

            entry: dict[str, object] = {
                "id": mdir.name,
                "primaryTitleId": tid,
                "titleIds": aliases,
                "gameName": TITLE_NAMES.get(tid, tid),
                "name": meta.get("name", mdir.name),
                "version": meta.get("version", ver_txt),
                "mode": meta.get("mode", meta.get("type", meta.get("category", "both"))),
                "desc": meta.get("desc", meta.get("description", "")),
                "open": meta.get("open", meta.get("openkey", meta.get("open_key", ""))),
                "author": meta.get("author", meta.get("by", "")),
                "pluginName": plugin.name,
                "pluginUrl": raw_url(plugin.relative_to(ROOT)),
                "pluginSha256": p_sha,
                "pluginSize": p_size,
            }
            if (mdir / "meta.ini").is_file():
                entry["metaUrl"] = raw_url((mdir / "meta.ini").relative_to(ROOT))
                entry["metaSha256"] = sha256_file(mdir / "meta.ini")
            if (mdir / "controls.txt").is_file():
                entry["controlsUrl"] = raw_url((mdir / "controls.txt").relative_to(ROOT))
                entry["controlsSha256"] = sha256_file(mdir / "controls.txt")

            data_dir = mdir / "data"
            bundle_path = mdir / "data.tar.gz"
            if data_dir.is_dir():
                b_sha, b_size = build_deterministic_targz(data_dir, bundle_path)
                entry["dataBundleUrl"] = raw_url(bundle_path.relative_to(ROOT))
                entry["dataBundleSha256"] = b_sha
                entry["dataBundleSize"] = b_size
            elif bundle_path.is_file():
                bundle_path.unlink()

            mods_out.append(entry)

    catalog = {
        "schema": 1,
        "repo": "BlowGuardian/SmackdModLoader-mods",
        "mods": mods_out,
    }
    (ROOT / "catalog.json").write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")

    hash_lines = [f"{plugin_hashes[name]}  {name}" for name in sorted(plugin_hashes.keys(), key=str.lower)]
    (ROOT / "plugin_hashes.txt").write_text("\n".join(hash_lines) + "\n", encoding="utf-8")

    print(f"Generated catalog.json ({len(mods_out)} mods) and plugin_hashes.txt ({len(hash_lines)} plugins)")


if __name__ == "__main__":
    main()
