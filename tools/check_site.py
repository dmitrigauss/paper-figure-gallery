#!/usr/bin/env python3
"""Static validation for the offline paper-figure static site."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "index.html"
CSS = ROOT / "style.css"
APP_JS = ROOT / "app.js"
DATA_JSON = ROOT / "data" / "figures.json"
DATA_JS = ROOT / "data" / "figures-data.js"
IMAGES_DIR = ROOT / "images"

REQUIRED_KEYS = {"order", "figure_label", "title", "doi", "local_file", "topic"}


def main() -> None:
    records = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    if len(records) != 10:
        raise AssertionError(f"expected 10 records, got {len(records)}")

    orders = []
    for record in records:
        missing = REQUIRED_KEYS - set(record)
        if missing:
            raise AssertionError(f"missing keys {sorted(missing)} in record {record.get('order')}")
        orders.append(record["order"])
        image = IMAGES_DIR / record["local_file"]
        if not image.is_file() or image.stat().st_size == 0:
            raise AssertionError(f"missing image: {image}")

    if sorted(orders) != list(range(1, 11)):
        raise AssertionError(f"order numbers must be 1..10, got {orders}")

    html = HTML.read_text(encoding="utf-8")
    app_js = APP_JS.read_text(encoding="utf-8")
    data_js = DATA_JS.read_text(encoding="utf-8")
    css = CSS.read_text(encoding="utf-8")

    for reference in ["style.css", "app.js", "data/figures-data.js"]:
        if reference not in html:
            raise AssertionError(f"index.html missing reference: {reference}")
    if not css.strip():
        raise AssertionError("style.css is empty")
    if "fetch(" in app_js:
        raise AssertionError("site must use embedded metadata, not fetch()")

    prefix = "window.FIGURES = "
    data_lines = data_js.splitlines()
    if not data_lines[0].startswith("//"):
        raise AssertionError("figures-data.js should start with a generated comment")
    payload = "\n".join(data_lines[1:])
    if not payload.startswith(prefix):
        raise AssertionError("figures-data.js must assign window.FIGURES")
    embedded = json.loads(payload[len(prefix):].rstrip().rstrip(";"))
    embedded_keys = [{k: record[k] for k in REQUIRED_KEYS} for record in embedded]
    clean_records = [{k: record[k] for k in REQUIRED_KEYS} for record in records]
    if embedded_keys != clean_records:
        raise AssertionError("embedded metadata differs from figures.json")

    html_ids = set(re.findall(r'id="([^"]+)"', html))
    used_ids = set()
    for match in re.finditer(r"\$\('([^']+)'\)|getElementById\('([^']+)'\)", app_js):
        used_ids.add(match.group(1) or match.group(2))
    missing_ids = used_ids - html_ids
    if missing_ids:
        raise AssertionError(f"app.js references missing HTML ids: {sorted(missing_ids)}")

    node = shutil.which("node")
    if node:
        subprocess.run([node, "--check", str(APP_JS)], check=True)
    else:
        print("node not available; skipped JavaScript syntax check")

    print(f"site checks passed: {len(records)} figures, {len(used_ids)} UI ids")


if __name__ == "__main__":
    main()
