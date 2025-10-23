from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# database connector
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="FYP",
        database="fyp_grocery"
    )
# code adapted from youtube video, Python - Connect to MySQL Database with PyCharm - https://www.youtube.com/watch?v=elWvom3F2tQ

# home page
@app.route("/")
def index():
    return render_template("index.html")

# products page
@app.route("/products", methods=["GET", "POST"])
def products():
    db = get_db()
    cur = db.cursor(dictionary=True)

    # add product
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if name:
            cur.execute("INSERT INTO product (name) VALUES (%s)", (name,))
            db.commit()

    # fetch products
    cur.execute("SELECT id, name FROM product ORDER BY id ASC")
    products = cur.fetchall()

    cur.close()
    db.close()

    return render_template("products.html", products=products)

# edit products
@app.route("/products/<int:id>/edit", methods=["GET", "POST"])
def edit_product(id):
    db = get_db()
    cur = db.cursor(dictionary=True)

    #edit product
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if name:
            cur.execute("UPDATE product SET name = %s WHERE id = %s", (name, id))
            db.commit()
        cur.close()
        db.close()
        return redirect(url_for("products"))

    # fetch products
    cur.execute("SELECT id, name FROM product WHERE id = %s", (id,))
    product = cur.fetchone()

    cur.close()
    db.close()
    return render_template("edit_product.html", product=product)

# delete products
@app.route("/products/<int:id>/delete", methods=["POST"])
def delete_product(id):
    db = get_db()
    cur = db.cursor()
    cur.execute("DELETE FROM product WHERE id = %s", (id,))
    db.commit()
    cur.close()
    db.close()
    return redirect(url_for("products"))

# code adapted from youtube video, Flask CRUD App with MySQL & XAMPP | Simple Backend & Frontend Tutorial - https://www.youtube.com/watch?v=3YKyyskO_fE&t=482s
# code adapted from IS3312 Project Phase 2 and

if __name__ == "__main__":
    app.run(debug=True)
