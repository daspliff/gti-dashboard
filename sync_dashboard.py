#!/usr/bin/env python3
"""
sync_dashboard.py — Reads the VW GTI maintenance spreadsheet and regenerates
the dashboard HTML with updated data.

Usage:
    python3 sync_dashboard.py

Requirements:
    - openpyxl (pip install openpyxl)

What it does:
    1. Opens the Excel file at SPREADSHEET_PATH
    2. Reads the "Summary" sheet for all service entries
    3. Regenerates index.html with the updated serviceData array
"""

import json
import re
import os
from datetime import datetime

# ──────────────────────────────────────────────────────────────
# CONFIGURATION — Update these paths if you move files around
# ──────────────────────────────────────────────────────────────
SPREADSHEET_PATH = os.path.expanduser(
    "~/Downloads/2017 VW GTI Maintenance Log.xlsx"
)
DASHBOARD_PATH = os.path.join(os.path.dirname(__file__), "index.html")

# Keywords that indicate a warranty service (cost will be $0)
WARRANTY_KEYWORDS = ["warranty", "recall"]


def read_spreadsheet(path):
    """Read the Summary sheet and return a list of service records."""
    try:
        import openpyxl
    except ImportError:
        print("ERROR: openpyxl is required. Install it with:")
        print("  pip install openpyxl")
        print("  — or —")
        print("  mamba activate geospatial")
        raise SystemExit(1)

    wb = openpyxl.load_workbook(path, data_only=True)
    ws = wb["Summary"]

    records = []
    for i, row in enumerate(ws.iter_rows(min_row=1, max_row=ws.max_row, values_only=True)):
        # Row 3 (index 2) is the header row; data starts at row 4 (index 3)
        if i < 3:
            continue

        date_val, shop, odometer, service, cost = row[0], row[1], row[2], row[3], row[4]

        # Stop at first empty row
        if date_val is None:
            break

        # Parse date
        if isinstance(date_val, datetime):
            date_str = date_val.strftime("%Y-%m-%d")
        else:
            date_str = str(date_val).split(" ")[0]

        # Parse odometer
        try:
            miles = int(float(odometer))
        except (TypeError, ValueError):
            miles = 0

        # Parse cost
        try:
            cost_val = round(float(cost), 2)
        except (TypeError, ValueError):
            cost_val = 0.0

        # Detect warranty
        service_str = str(service) if service else ""
        is_warranty = (
            cost_val == 0
            and any(kw in service_str.lower() for kw in WARRANTY_KEYWORDS)
        )

        record = {
            "date": date_str,
            "shop": str(shop).strip() if shop else "",
            "miles": miles,
            "service": service_str.strip(),
            "cost": cost_val,
        }
        if is_warranty:
            record["warranty"] = True

        records.append(record)

    wb.close()
    return records


def format_js_data(records):
    """Format the records as a JavaScript array string."""
    lines = ["const serviceData = ["]
    for r in records:
        parts = [
            f'date: "{r["date"]}"',
            f'shop: "{r["shop"]}"',
            f'miles: {r["miles"]}',
            f'service: {json.dumps(r["service"])}',
            f'cost: {r["cost"]}',
        ]
        if r.get("warranty"):
            parts.append("warranty: true")
        lines.append(f'    {{ {", ".join(parts)} }},')
    lines.append("];")
    return "\n".join(lines)


def update_dashboard(html_path, js_data_str):
    """Replace the serviceData array in the dashboard HTML."""
    with open(html_path, "r", encoding="utf-8") as f:
        html = f.read()

    # Match the existing serviceData block
    pattern = r"const serviceData = \[.*?\];"
    match = re.search(pattern, html, re.DOTALL)

    if not match:
        print("ERROR: Could not find 'const serviceData = [...]' in index.html.")
        print("Make sure the dashboard HTML hasn't been modified in an incompatible way.")
        raise SystemExit(1)

    updated_html = html[: match.start()] + js_data_str + html[match.end() :]

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(updated_html)


def main():
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("  GTI Dashboard Sync")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print()

    # Check paths
    if not os.path.exists(SPREADSHEET_PATH):
        print(f"ERROR: Spreadsheet not found at:\n  {SPREADSHEET_PATH}")
        print("\nUpdate SPREADSHEET_PATH in this script if you moved the file.")
        raise SystemExit(1)

    if not os.path.exists(DASHBOARD_PATH):
        print(f"ERROR: Dashboard not found at:\n  {DASHBOARD_PATH}")
        raise SystemExit(1)

    # Read data
    print(f"📄 Reading spreadsheet...")
    print(f"   {SPREADSHEET_PATH}")
    records = read_spreadsheet(SPREADSHEET_PATH)
    print(f"   Found {len(records)} service entries")

    # Stats
    total_cost = sum(r["cost"] for r in records)
    max_miles = max(r["miles"] for r in records)
    latest = records[-1]
    print(f"\n📊 Summary:")
    print(f"   Total spent:    ${total_cost:,.2f}")
    print(f"   Current miles:  {max_miles:,}")
    print(f"   Latest service: {latest['date']} — {latest['service'][:60]}...")

    # Update dashboard
    js_data = format_js_data(records)
    update_dashboard(DASHBOARD_PATH, js_data)
    print(f"\n✅ Dashboard updated!")
    print(f"   {DASHBOARD_PATH}")
    print(f"\n   Open in browser: open '{DASHBOARD_PATH}'")
    print()


if __name__ == "__main__":
    main()
