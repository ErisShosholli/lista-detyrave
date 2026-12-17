from flask import (Flask, abort, flash, redirect,
                   render_template, request, url_for)

app = Flask(__name__)
app.secret_key = "ndryshoje-kete-me-nje-celes-te-gjate"

# Ruhet në memorie: fshihet kur rinis serverin
detyrat = []
id_tjeter = 1


def gjej_detyren(detyra_id):
    for d in detyrat:
        if d["id"] == detyra_id:
            return d
    abort(404)


@app.route("/")
def ballina():
    return render_template("index.html", detyrat=detyrat)


@app.route("/shto", methods=["POST"])
def shto():
    global id_tjeter
    teksti = request.form.get("teksti", "").strip()

    if not teksti:
        flash("Shkruaj diçka para se ta shtosh.")
    elif len(teksti) > 100:
        flash("Detyra mund të ketë deri në 100 shkronja.")
    else:
        detyrat.append({"id": id_tjeter, "teksti": teksti, "kryer": False})
        id_tjeter += 1

    return redirect(url_for("ballina"))


@app.route("/kryej/<int:detyra_id>", methods=["POST"])
def kryej(detyra_id):
    d = gjej_detyren(detyra_id)
    d["kryer"] = not d["kryer"]
    return redirect(url_for("ballina"))


@app.route("/fshi/<int:detyra_id>", methods=["POST"])
def fshi(detyra_id):
    d = gjej_detyren(detyra_id)
    detyrat.remove(d)
    return redirect(url_for("ballina"))
