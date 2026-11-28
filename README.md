# 2017 VW GTI — Maintenance Dashboard

A standalone maintenance tracking dashboard for a 2017 Volkswagen GTI.

## Files

| File | Purpose |
|------|---------|
| `index.html` | The dashboard — open in any browser |
| `data.js` | Generated service log data (`window.GTI_SERVICE_DATA`) |
| `sync_dashboard.py` | Reads the Excel spreadsheet and regenerates `data.js` |
| `requirements.txt` | Python dependency (`openpyxl`) |

## Quick Start

1. Open `index.html` in any browser — that's it, the dashboard works immediately with no server required.

## Updating After a New Service

1. Add a new row to the **Summary** sheet in the Excel spreadsheet
2. Install the dependency (one time): `pip install -r requirements.txt`
3. Run the sync:
   ```bash
   python3 sync_dashboard.py
   ```
   (Or pass a custom path: `python3 sync_dashboard.py "/path/to/log.xlsx"` or set `GTI_SPREADSHEET_PATH`.)
4. Refresh `index.html` in your browser

## Running on Another Machine

Copy these files plus the Excel spreadsheet to the new machine, then:

```bash
pip install -r requirements.txt
python3 sync_dashboard.py "/path/to/2017 VW GTI Maintenance Log.xlsx"
open index.html
```

No special environment, build tools, or server required.
