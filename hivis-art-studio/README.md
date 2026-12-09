
# Hivi's Art Studio

A dark-themed digital art commission shop built for the COBOL Online Shop activity.

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/heaviliaa/hivis-art-studio)

## Technology

- **Frontend:** HTML, CSS, JavaScript
- **API / web server:** Python Flask
- **Business logic:** GnuCOBOL

## How the three parts work together

1. The customer chooses commission types and quantities in the browser.
2. JavaScript sends the quantities as JSON to Flask at `POST /api/order`.
3. Flask passes the four quantities to the compiled COBOL program.
4. COBOL checks available commission slots and calculates each subtotal and the grand total.
5. COBOL prints the result. Flask reads it and returns JSON to the browser.
6. JavaScript displays the result returned by the backend.

**Important:** COBOL performs the order calculations and slot-limit checks. Flask handles the request, runs the COBOL program, and returns the result to the website.

## Run in GitHub Codespaces

Open the repository in Codespaces, then run these commands one at a time:

```bash
sudo apt-get update
sudo apt-get install -y gnucobol
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

When Codespaces asks, open port **5000** in the browser.

The Flask app compiles the COBOL source automatically when needed.

## Test the API

With the app running, open a second terminal and run:

```bash
curl -X POST http://127.0.0.1:5000/api/order \
  -H "Content-Type: application/json" \
  -d '{"quantities":{"portrait":1,"halfbody":2,"fullbody":0,"chibi":1}}'
```

Expected total: **₱950** (₱150 + ₱600 + ₱200).

To test stock validation, try requesting 11 portraits. The COBOL program should reject the order because only 10 portrait slots are available.

## Project Files

- `app.py` — Flask routes and communication with COBOL
- `cobol/commission.cob` — order validation, subtotals, and grand total
- `templates/index.html` — storefront structure
- `static/css/style.css` — visual design
- `static/js/script.js` — quantity selection, API request, and result display
- `static/images/` — commission artwork images

## Notes

This is a classroom demonstration storefront. It calculates orders but does not collect payments or permanently reserve commission slots.
