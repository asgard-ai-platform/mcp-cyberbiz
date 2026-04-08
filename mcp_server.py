#!/usr/bin/env python3
"""CYBERBIZ MCP Server — stdio 入口"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import tools.order_tools          # noqa: F401 — 10 tools
import tools.customer_tools       # noqa: F401 — 25 tools
import tools.product_tools        # noqa: F401 — 16 tools
import tools.collection_tools     # noqa: F401 — 12 tools
import tools.promotion_tools      # noqa: F401 — 11 tools
import tools.branch_store_tools   # noqa: F401 — 8 tools
import tools.pos_tools            # noqa: F401 — 6 tools
import tools.stock_tools          # noqa: F401 — 11 tools
import tools.invoice_tools        # noqa: F401 — 2 tools
import tools.content_tools        # noqa: F401 — 7 tools
import tools.custom_field_tools   # noqa: F401 — 4 tools

from app import mcp


def main():
    mcp.run()


if __name__ == "__main__":
    main()
