#!/usr/bin/env python3
"""Скриншоты страниц приложения WT-11 в headless Chrome."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cdp_shot import Chrome

BASE = Path(__file__).resolve().parents[2]
OUT = BASE / "docs" / "screenshots"
OUT.mkdir(parents=True, exist_ok=True)

BASE_URL = "http://localhost:3100"

jobs = [
    ("ui-01-home", "/", True),
    ("ui-02-about", "/about", True),
    ("ui-03-products", "/products", True),
    ("ui-04-product-detail", "/products/1", True),
    ("ui-05-contacts", "/contacts", True),
    ("ui-06-api", "/api/products", False),
]

chrome = Chrome()
try:
    for name, path, full in jobs:
        chrome.open(BASE_URL + path)
        chrome.screenshot(str(OUT / f"{name}.png"), full=full, width=1440)
        print(name)
finally:
    chrome.close()
