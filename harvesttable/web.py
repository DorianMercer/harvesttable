"""Flask UI (thin over the service layer)."""
from flask import Flask, render_template

from . import db

app = Flask(__name__)
DB = "instance/harvesttable.db"


def conn():
    return db.connect(DB)


@app.route("/")
def floor():
    c = conn()
    ctx = dict(stats=db.stats(c, 1), tables=db.tables(c, 1))
    c.close()
    return render_template("floor.html", **ctx)


@app.route("/menu")
def menu():
    c = conn()
    items = db.menu(c, 1)
    c.close()
    return render_template("menu.html", items=items)


if __name__ == "__main__":
    app.run(debug=True)
