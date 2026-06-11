#!/usr/bin/env python3
"""Fetch the latest available official ICLR LaTeX template files."""

from __future__ import annotations

import datetime as dt
import io
import json
import sys
import urllib.error
import urllib.request
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper"
PAPER.mkdir(exist_ok=True)
STATUS = PAPER / "template_status.json"


def get_bytes(url: str) -> bytes | None:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "robotics-paper-batch/1.0"})
        with urllib.request.urlopen(req, timeout=25) as resp:
            if getattr(resp, "status", 200) != 200:
                return None
            return resp.read()
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError):
        return None


def main() -> int:
    checked = []
    current_year = dt.date.today().year
    # In June 2026 the current official public style is expected to be ICLR 2026,
    # but try the next year first in case ICLR has already published it.
    for year in range(current_year + 1, 2023, -1):
        prefix = f"iclr{year}_conference"
        folder = f"iclr{year}"
        raw_base = f"https://raw.githubusercontent.com/ICLR/Master-Template/master/{folder}/{prefix}"
        sty = get_bytes(raw_base + ".sty")
        bst = get_bytes(raw_base + ".bst")
        tex = get_bytes(raw_base + ".tex")
        support = {
            "fancyhdr.sty": get_bytes(f"https://raw.githubusercontent.com/ICLR/Master-Template/master/{folder}/fancyhdr.sty"),
            "natbib.sty": get_bytes(f"https://raw.githubusercontent.com/ICLR/Master-Template/master/{folder}/natbib.sty"),
            "math_commands.tex": get_bytes(f"https://raw.githubusercontent.com/ICLR/Master-Template/master/{folder}/math_commands.tex"),
        }
        checked_row = {
            "year": year,
            "folder_sty": sty is not None,
            "folder_bst": bst is not None,
            "folder_tex": tex is not None,
            "zip": False,
        }
        checked.append(checked_row)
        if sty and bst:
            (PAPER / f"{prefix}.sty").write_bytes(sty)
            (PAPER / f"{prefix}.bst").write_bytes(bst)
            if tex:
                (PAPER / f"{prefix}_official_shell.tex").write_bytes(tex)
            for name, blob in support.items():
                if blob:
                    (PAPER / name).write_bytes(blob)
            payload = {
                "status": "fetched",
                "year": year,
                "package": prefix,
                "source": f"https://github.com/ICLR/Master-Template/tree/master/{folder}",
                "checked": checked,
                "fetched_utc": dt.datetime.utcnow().isoformat(timespec="seconds") + "Z",
            }
            STATUS.write_text(json.dumps(payload, indent=2), encoding="utf-8")
            print(json.dumps(payload, indent=2))
            return 0

        zip_url = f"https://raw.githubusercontent.com/ICLR/Master-Template/master/{folder}.zip"
        archive = get_bytes(zip_url)
        checked_row["zip"] = archive is not None
        if archive:
            try:
                with zipfile.ZipFile(io.BytesIO(archive)) as zf:
                    names = set(zf.namelist())
                    needed = [f"{prefix}.sty", f"{prefix}.bst"]
                    if all(any(name.endswith(n) for name in names) for n in needed):
                        for member in names:
                            leaf = Path(member).name
                            if leaf in {f"{prefix}.sty", f"{prefix}.bst", f"{prefix}.tex", "fancyhdr.sty", "natbib.sty", "math_commands.tex"}:
                                target = f"{prefix}_official_shell.tex" if leaf == f"{prefix}.tex" else leaf
                                (PAPER / target).write_bytes(zf.read(member))
                        payload = {
                            "status": "fetched",
                            "year": year,
                            "package": prefix,
                            "source": zip_url,
                            "checked": checked,
                            "fetched_utc": dt.datetime.utcnow().isoformat(timespec="seconds") + "Z",
                        }
                        STATUS.write_text(json.dumps(payload, indent=2), encoding="utf-8")
                        print(json.dumps(payload, indent=2))
                        return 0
            except zipfile.BadZipFile:
                checked_row["zip_bad"] = True
    payload = {
        "status": "failed",
        "reason": "No official ICLR style/bst pair could be fetched from ICLR/Master-Template.",
        "checked": checked,
        "fetched_utc": dt.datetime.utcnow().isoformat(timespec="seconds") + "Z",
    }
    STATUS.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
