#!/usr/bin/env python3
"""CYBERBIZ API 連線測試 — 驗證 HMAC 認證是否正常"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

from config.settings import get_headers, BASE_URL, CYBERBIZ_USERNAME

import requests


def test_connection():
    path = "/v1/products"
    url = f"{BASE_URL}{path}"
    headers = get_headers("GET", path)

    print(f"Testing connection to {url}")
    print(f"Username: {CYBERBIZ_USERNAME}")
    print(f"Headers: {headers}")
    print()

    try:
        resp = requests.get(url, headers=headers, params={"per_page": 1}, timeout=30)
        print(f"Status: {resp.status_code}")
        print(f"Response: {resp.text[:500]}")
        if resp.status_code == 200:
            print("\n✅ Connection successful!")
        else:
            print(f"\n❌ Connection failed with status {resp.status_code}")
    except Exception as e:
        print(f"\n❌ Connection error: {e}")


if __name__ == "__main__":
    test_connection()
