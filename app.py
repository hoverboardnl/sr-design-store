from flask import Flask, render_template
import sqlite3

app = Flask(__name__)
APP_NAME = "SR Design"

def get_db():
    return sqlite3.connect("srdesign.db")

@app.route("/")
def index():
    db = get_db()
    products = db.execute(
        "SELECT id, name, description, price, image FROM products"
    ).fetchall()
    db.close()

    return render_template(
        "index.html",
        app_name=APP_NAME,
        products=[
            {
                "id": p[0],
                "name": p[1],
                "description": p[2],
                "price": p[3],
                "image": p[4]
            } for p in products
        ]
    )

@app.route("/product/<int:product_id>")
def product(product_id):
    db = get_db()
    p = db.execute(
        "SELECT id, name, description, price, image FROM products WHERE id=?",
        (product_id,)
    ).fetchone()
    db.close()

    return render_template(
        "product.html",
        app_name=APP_NAME,
        product={
            "id": p[0],
            "name": p[1],
            "description": p[2],
            "price": p[3],
            "image": p[4]
        }
    )

if __name__ == "__main__":
    app.run(debug=True)