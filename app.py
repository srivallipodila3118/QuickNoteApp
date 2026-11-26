from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

def get_db():
    conn = sqlite3.connect("notes.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add_note", methods=["POST"])
def add_note():
    data = request.json
    note = data.get("note", "").strip()

    if not note:
        return jsonify({"error": "Note is empty"}), 400

    conn = get_db()
    conn.execute("INSERT INTO notes (content) VALUES (?)", (note,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Note saved successfully!"})

@app.route("/get_notes")
def get_notes():
    conn = get_db()
    notes = conn.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()
    conn.close()

    return jsonify([dict(n) for n in notes])

if __name__ == "__main__":
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

    app.run(debug=True)