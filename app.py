from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "mysecretkey123"  # change this to your own random string
ADMIN_TOKEN = "ADMINK7272#$"

# temporary in-memory storage
products = []

# ---------------- Routes ----------------
@app.route("/")
def index():
    return render_template("index.html", products=products)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        token = request.form.get("token")
        if token == ADMIN_TOKEN:
            session["is_admin"] = True
            flash("Logged in successfully!")
            return redirect(url_for("index"))
        flash("Invalid token.")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("is_admin", None)
    flash("Logged out.")
    return redirect(url_for("index"))

@app.route("/add", methods=["GET", "POST"])
def add_product():
    if not session.get("is_admin"):
        flash("You must be admin to add products.")
        return redirect(url_for("login"))

    if request.method == "POST":
        title = request.form["title"]
        price = request.form["price"]
        url = request.form["url"]
        description = request.form["description"]
        products.append({
            "title": title,
            "price": price,
            "url": url,
            "description": description
        })
        flash("Product added successfully!")
        return redirect(url_for("index"))

    return render_template("add_product.html")

# ---------------- New Pages ----------------


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")

@app.route("/terms")
def terms():
    return render_template("terms.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)
