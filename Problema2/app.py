import matplotlib
matplotlib.use("Agg")

from flask import Flask, url_for
from data import genereaza_grafice

app = Flask(__name__)


# Pagina principala
@app.route('/')
def index():
    ret = "<h1>Tema 5 - Problema 2</h1>"
    ret += "<a href=" + url_for("grafice") + ">Grafice din data.csv</a>"
    return ret


# Pagina cu cele 3 grafice
@app.route('/grafice')
def grafice():
    genereaza_grafice("static/imagini")
    ret = "<a href=" + url_for("index") + ">Acasa</a><br/>"
    for nume in ["toate", "primele", "ultimele"]:
        ret += "<img src=" + url_for("static", filename=f"imagini/{nume}.png") + "><br/>"
    return ret


if __name__ == "__main__":
    app.run(debug=1)