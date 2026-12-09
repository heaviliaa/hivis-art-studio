from flask import Flask, render_template, request, jsonify
from pathlib import Path
import subprocess

BASE_DIR = Path(__file__).resolve().parent
COBOL_SOURCE = BASE_DIR / "cobol" / "commission.cob"
COBOL_BINARY = BASE_DIR / "bin" / "commission"

PRODUCTS = [
    {"id": "portrait", "name": "Portrait Commission", "description": "A polished character portrait.", "price": 150, "stock": 10, "symbol": "✦"},
    {"id": "halfbody", "name": "Half-Body Commission", "description": "A character illustration from the waist up.", "price": 300, "stock": 8, "symbol": "✧"},
    {"id": "fullbody", "name": "Full-Body Commission", "description": "A complete character illustration.", "price": 500, "stock": 5, "symbol": "◇"},
    {"id": "chibi", "name": "Chibi Commission", "description": "A cute stylized chibi illustration.", "price": 200, "stock": 12, "symbol": "♡"},
]

app = Flask(__name__)


def compile_cobol():
    """Compile the COBOL program when the app starts, if needed."""
    COBOL_BINARY.parent.mkdir(parents=True, exist_ok=True)
    if not COBOL_BINARY.exists() or COBOL_BINARY.stat().st_mtime < COBOL_SOURCE.stat().st_mtime:
        result = subprocess.run(
            ["cobc", "-x", "-free", "-o", str(COBOL_BINARY), str(COBOL_SOURCE)],
            capture_output=True, text=True
        )
        if result.returncode != 0:
            raise RuntimeError("COBOL compilation failed: " + result.stderr)


@app.get("/")
def home():
    return render_template("index.html", products=PRODUCTS)


@app.get("/api/products")
def get_products():
    return jsonify({"products": PRODUCTS})


@app.post("/api/order")
def calculate_order():
    data = request.get_json(silent=True) or {}
    quantities = data.get("quantities")

    if not isinstance(quantities, dict):
        return jsonify({"success": False, "message": "Please send product quantities."}), 400

    ordered = []
    cobol_args = []
    for product in PRODUCTS:
        raw_qty = quantities.get(product["id"], 0)
        if isinstance(raw_qty, bool) or not isinstance(raw_qty, int) or raw_qty < 0:
            return jsonify({"success": False, "message": "Quantities must be whole numbers zero or higher."}), 400
        ordered.append({"id": product["id"], "quantity": raw_qty})
        cobol_args.append(str(raw_qty))

    try:
        compile_cobol()
        result = subprocess.run(
            [str(COBOL_BINARY), *cobol_args],
            capture_output=True, text=True, timeout=5
        )
    except FileNotFoundError:
        return jsonify({"success": False, "message": "GnuCOBOL is not installed. Run the setup commands in README.md."}), 500
    except Exception as exc:
        return jsonify({"success": False, "message": f"Could not run the COBOL calculator: {exc}"}), 500

    output = result.stdout.strip()
    if result.returncode != 0 or not output.startswith("OK|"):
        message = output.removeprefix("ERROR|") or result.stderr.strip() or "The order could not be processed."
        return jsonify({"success": False, "message": message}), 400

    parts = output.split("|")
    # COBOL returns: OK|subtotal1|subtotal2|subtotal3|subtotal4|total
    if len(parts) != 6:
        return jsonify({"success": False, "message": "Unexpected response from COBOL."}), 500

    subtotals = [int(value) for value in parts[1:5]]
    total = int(parts[5])
    line_items = []
    for product, qty, subtotal in zip(PRODUCTS, [x["quantity"] for x in ordered], subtotals):
        if qty:
            line_items.append({
                "name": product["name"],
                "quantity": qty,
                "unit_price": product["price"],
                "subtotal": subtotal
            })

    return jsonify({
        "success": True,
        "message": "Your order was calculated successfully by the COBOL backend.",
        "items": line_items,
        "subtotals": subtotals,
        "total": total,
        "processed_by": "COBOL"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
