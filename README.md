# 2017 VW GTI — Maintenance Dashboard

A standalone maintenance tracking dashboard for a 2017 Volkswagen GTI.

## Files

| File | Purpose |
|------|---------|
| `index.html` | The dashboard — open in any browser |
| `sync_dashboard.py` | Reads the spreadsheet and updates the dashboard |
| `requirements.txt` | Python dependency (openpyxl) |

## Quick Start

1. Open `index.html` in any browser — that's it, the dashboard works immediately.

## Updating After a New Service

1. Add a new row to the **Summary** sheet in the Excel spreadsheet
2. Install the dependency (one time): `pip install -r requirements.txt`
3. Run the sync: `python3 sync_dashboard.py`
4. Refresh `index.html` in your browser

## Running on Another Machine

Copy these 3 files plus the Excel spreadsheet to the new machine. Then:

```bash
pip install -r requirements.txt
```

Edit the `SPREADSHEET_PATH` at the top of `sync_dashboard.py` if the spreadsheet is in a different location, then run:

```bash
python3 sync_dashboard.py
open index.html
```

No special environment, build tools, or server required.
