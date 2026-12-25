import json
import os
import sqlite3
from pathlib import Path
from urllib.request import urlopen
from flask import Flask, abort, redirect, render_template, request

app = Flask(__name__)
folder = Path(os.getenv("RAILWAY_VOLUME_MOUNT_PATH", app.root_path))
database = folder / "tech.db"
partner = os.getenv("PARTNER_URL", "http://127.0.0.1:5002").rstrip("/")


def query(sql, values=()):
    with sqlite3.connect(database) as db:
        db.row_factory = sqlite3.Row
        return [dict(row) for row in db.execute(sql, values)]


query("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, name TEXT, price REAL)")


@app.get("/api/products")
def products():
    return query("SELECT * FROM products ORDER BY id")


def external_products():
    try:
        with urlopen(partner + "/api/products", timeout=4) as response:
            items = json.load(response)
        if isinstance(items, list):
            return [{"name": str(p["name"]), "price": float(p["price"])} for p in items]
    except (OSError, ValueError, KeyError, TypeError):
        return None


@app.get("/")
def index():
    product_id = request.args.get("edit", type=int)
    local = products()
    item = next((p for p in local if p["id"] == product_id), None)
    return render_template("index.html", local=local, external=external_products(), item=item)


@app.post("/save")
def save():
    name = request.form["name"].strip()
    price = request.form.get("price", type=float)
    if not name or price is None or not 0 <= price <= 999999.99:
        abort(400)
    if request.form.get("id"):
        query("UPDATE products SET name=?, price=? WHERE id=?", (name, round(price, 2), request.form["id"]))
    else:
        query("INSERT INTO products (name, price) VALUES (?, ?)", (name, round(price, 2)))
    return redirect("/")


@app.post("/delete/<int:product_id>")
def delete(product_id):
    query("DELETE FROM products WHERE id=?", (product_id,))
    return redirect("/")


if __name__ == "__main__":
    app.run(port=5001)
