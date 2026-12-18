import csv
import io
import requests
from flask import Flask, render_template

app = Flask(__name__)

# Replace with your actual Google Sheet ID and sheet/tab name
SHEET_ID = "1KOoVrNykUQCa_FDJfLEGVL8yhhXitPXHANlkgvgiVYY"
SHEET_NAME = "Sheet1"

CSV_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:csv&sheet={SHEET_NAME}"


def fetch_sheet_data():
    response = requests.get(CSV_URL, timeout=10)
    response.raise_for_status()

    reader = csv.DictReader(io.StringIO(response.text))
    records = []
    for row in reader:
        records.append({
            "Name": row.get("Name", "").strip(),
            "DOB": row.get("DOB", "").strip(),
            "City": row.get("City", "").strip(),
        })
    return records


@app.route("/")
def index():
    try:
        people = fetch_sheet_data()
        error = None
    except Exception as exc:
        people = []
        error = f"Could not load Google Sheet: {exc}"
    return render_template("index.html", people=people, error=error)


if __name__ == "__main__":
    app.run(debug=True)
