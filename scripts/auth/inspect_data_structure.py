#!/usr/bin/env python3
"""CYBERBIZ API 資料結構探查 — 查看實際回傳格式"""
import sys
import os
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

from tools.base_tool import api_get


SAMPLE_ENDPOINTS = [
    ("products", {}),
    ("orders", {}),
    ("customers", {}),
]


def inspect():
    for endpoint_key, params in SAMPLE_ENDPOINTS:
        print(f"\n{'='*60}")
        print(f"Endpoint: {endpoint_key}")
        print(f"{'='*60}")
        result = api_get(endpoint_key, params={"per_page": 1, **(params or {})})
        print(json.dumps(result, indent=2, ensure_ascii=False, default=str)[:2000])


if __name__ == "__main__":
    inspect()
