# Hivi's Art Studio

A digital art commission shop built for the COBOL Online Shop activity. Where people can commission an artist to create an artwork of their desired character or OC!

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/heaviliaa/hivis-art-studio)

## Microsoft Learn Achievement

Completed the **Code with GitHub Codespaces** training.

[View My Microsoft Learn Achievement](https://learn.microsoft.com/api/achievements/share/en-us/JazzerinePinesMArado-1621/32NUMDWH?sharingId=18452CCE8D5F7442)

## Website Preview

[Open Hivi's Art Studio in GitHub Codespaces](https://codespaces.new/heaviliaa/hivis-art-studio)

## Technology Used

- **Frontend:** HTML, CSS, JavaScript
- **API / Web Server:** Python Flask
- **Business Logic:** GNU COBOL

## Project Features

- Displays digital art commission products with images and prices.
- Allows customers to select commission types and quantities.
- Calculates order subtotals and grand totals.
- Checks available commission slots.
- Connects the website to a Flask API.
- Uses COBOL to perform order calculations and validations.

## How the Three Parts Work Together

1. The customer chooses commission types and quantities on the website.
2. JavaScript sends the order information to the Flask API.
3. Flask passes the quantities to the COBOL program.
4. COBOL validates the quantities and calculates the subtotals and grand total.
5. Flask receives the result and returns it to the website.
6. JavaScript displays the order result to the customer.

**Important:** COBOL performs the actual order calculations and commission-slot validation. Flask handles API communication between the frontend and COBOL backend.

## How to Run in GitHub Codespaces

Open the repository in Codespaces and run these commands one at a time:

```bash
sudo apt-get update
sudo apt-get install -y gnucobol
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

When Codespaces asks, open port **5000** in the browser.

The Flask application compiles the COBOL source automatically when needed.

## Test the API

With the application running, open a second terminal and run:

```bash
curl -X POST http://127.0.0.1:5000/api/order \
  -H "Content-Type: application/json" \
  -d '{"quantities":{"portrait":1,"halfbody":2,"fullbody":0,"chibi":1}}'
```

Expected total: **₱950**

## Project Files

- `app.py` – Flask API and backend communication
- `cobol/commission.cob` – COBOL order calculations and validation
- `templates/index.html` – Website structure
- `static/css/style.css` – Website design
- `static/js/script.js` – Product selection and API requests
- `static/images/` – Commission product images

## Notes

This is a classroom demonstration storefront. It calculates orders but does not collect payments or permanently reserve commission slots.

---

**Project:** Hivi's Art Studio  
**Purpose:** COBOL Online Shopping Application