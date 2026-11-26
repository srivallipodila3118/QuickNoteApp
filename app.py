from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

DB_PATH = os.path.join(os.path.dirname(__file__), "notes.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# Create database table when the app starts
init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add_note", methods=["POST"])
def add_note():
    data = request.get_json(silent=True) or {}
    note = data.get("note", "").strip()

    if not note:
        return jsonify({"error": "Note is empty"}), 400

    conn = get_db()
    conn.execute(
        "INSERT INTO notes (content) VALUES (?)",
        (note,)
    )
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
@app.route("/edit_note/<int:note_id>", methods=["PUT"])
def edit_note(note_id):
    data = request.get_json(silent=True) or {}
    note = data.get("note", "").strip()

    if not note:
        return jsonify({"error": "Note is empty"}), 400

    conn = get_db()
    cursor = conn.execute(
        "UPDATE notes SET content = ? WHERE id = ?",
        (note, note_id)
    )
    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({"message": "Note updated successfully!"})


@app.route("/delete_note/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    conn = get_db()
    cursor = conn.execute(
        "DELETE FROM notes WHERE id = ?",
        (note_id,)
    )
    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({"message": "Note deleted successfully!"})

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")