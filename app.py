from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

DATABASE = "lost_found.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT NOT NULL,
            description TEXT NOT NULL,
            location TEXT NOT NULL,
            item_type TEXT NOT NULL,
            contact TEXT NOT NULL,
            date_reported TEXT NOT NULL,
            status TEXT DEFAULT 'Available'
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    conn = get_db()
    items = conn.execute(
        "SELECT * FROM items ORDER BY id DESC"
    ).fetchall()
    conn.close()

    return render_template("index.html", items=items)


@app.route("/add", methods=["POST"])
def add_item():

    item_name = request.form["item_name"]
    description = request.form["description"]
    location = request.form["location"]
    item_type = request.form["item_type"]
    contact = request.form["contact"]

    date_reported = datetime.now().strftime("%Y-%m-%d %H:%M")

    conn = get_db()

    conn.execute("""
        INSERT INTO items
        (item_name, description, location, item_type, contact, date_reported)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        item_name,
        description,
        location,
        item_type,
        contact,
        date_reported
    ))

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


@app.route("/claim/<int:item_id>")
def claim_item(item_id):

    conn = get_db()

    conn.execute(
        "UPDATE items SET status = 'Claimed' WHERE id = ?",
        (item_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


@app.route("/delete/<int:item_id>")
def delete_item(item_id):

    conn = get_db()

    conn.execute(
        "DELETE FROM items WHERE id = ?",
        (item_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)