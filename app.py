from flask import Flask, request, jsonify, render_template, redirect 
from pony import orm
from datetime import date,datetime 

app = Flask(__name__)

DB = orm.Database()


class Boravak(DB.Entity):
    id = orm.PrimaryKey(int, auto=True)
    ime_macke = orm.Required(str)
    pasmina = orm.Required(str)
    spol = orm.Required(str)
    starost = orm.Required(int)
    datum_dolaska = orm.Required(date)
    datum_odlaska = orm.Optional(date)
    status_boravka = orm.Required(str)
    opis = orm.Optional(str)


DB.bind(provider="sqlite", filename="database.sqlite", create_db=True)
DB.generate_mapping(create_tables=True)

@app.route("/boravak", methods=["POST"])
def dodaj_boravak():
    try:
        podaci = request.json

        ime_macke = podaci["ime_macke"]
        pasmina = podaci["pasmina"]
        spol = podaci["spol"]
        starost = podaci["starost"]
        datum_dolaska = datetime.strptime(
            podaci["datum_dolaska"], "%d-%m-%Y"
        ).date()

        datum_odlaska = None
        if podaci.get("datum_odlaska"):
            datum_odlaska = datetime.strptime(
                podaci["datum_odlaska"], "%d-%m-%Y"
            ).date()

        danas = date.today()
        if datum_dolaska > danas:
            status_boravka = "Nadolazeći"
        elif datum_odlaska is not None and datum_odlaska < danas:
            status_boravka = "Završen"
        else:
            status_boravka = "Aktivan"
        opis = podaci.get("opis")

        with orm.db_session:
            Boravak(
                ime_macke=ime_macke,
                pasmina=pasmina,
                spol=spol,
                starost=starost,
                datum_dolaska=datum_dolaska,
                datum_odlaska=datum_odlaska,
                status_boravka=status_boravka,
                opis=opis
            )

        return jsonify({"message": "Boravak dodan"}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/boravak", methods=["GET"])
def pregled_boravaka():
    try:
        with orm.db_session:
            boravci = []

            for boravak in orm.select(b for b in Boravak):
                boravci.append({
                    "id": boravak.id,
                    "ime_macke": boravak.ime_macke,
                    "pasmina": boravak.pasmina,
                    "spol": boravak.spol,
                    "starost": boravak.starost,
                    "datum_dolaska": str(boravak.datum_dolaska),
                    "datum_odlaska": str(boravak.datum_odlaska) if boravak.datum_odlaska else None,
                    "status_boravka": boravak.status_boravka,
                    "opis": boravak.opis
                })

            return jsonify(boravci), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/")
def pocetna():
    status = request.args.get("status")
    ime= request.args.get("ime","").strip()
    sort=request.args.get("sort", "")


    with orm.db_session: 
        boravci=list(Boravak.select())

        broj_aktivnih = len([b for b in boravci if b.status_boravka.lower() == "aktivan"])
        broj_nadolazecih = len([b for b in boravci if b.status_boravka.lower() == "nadolazeći"])
        broj_zavrsenih = len([b for b in boravci if b.status_boravka.lower() == "završen"])

        broj_muskih = len([b for b in boravci if b.spol.lower() == "muško"])
        broj_zenskih = len([b for b in boravci if b.spol.lower() == "žensko"])

        boravci_po_mjesecima = [0] * 12
        for boravak in boravci:
            if boravak.datum_dolaska:
                mjesec = boravak.datum_dolaska.month
                boravci_po_mjesecima[mjesec - 1] += 1




        if status:
           boravci = [b for b in boravci if b.status_boravka.lower() == status.lower()]

        if ime:
           boravci = [b for b in boravci if ime.lower() in b.ime_macke.lower()]
        if sort == "najraniji":
           boravci = sorted(boravci, key=lambda b: b.datum_dolaska)

        elif sort == "najkasniji":
            boravci = sorted(
                boravci,
                key=lambda b: b.datum_dolaska,
                reverse=True
                )

        return render_template(
            "index.html",
            boravci=boravci,
            odabrani_status=status,
            pretraga=ime,
            odabrani_sort=sort,
            broj_aktivnih=broj_aktivnih,
            broj_nadolazecih=broj_nadolazecih,
            broj_zavrsenih=broj_zavrsenih,
            broj_muskih=broj_muskih,
            broj_zenskih=broj_zenskih,
            boravci_po_mjesecima=boravci_po_mjesecima 
        )


@app.route("/boravak/<int:id>", methods=["PATCH"])
def uredi_boravak(id):
    try:
        podaci = request.json

        with orm.db_session:
            boravak = Boravak[id]

            if "ime_macke" in podaci:
                boravak.ime_macke = podaci["ime_macke"]

            if "pasmina" in podaci:
                boravak.pasmina = podaci["pasmina"]

            if "spol" in podaci:
                boravak.spol = podaci["spol"]

            if "starost" in podaci:
                boravak.starost = podaci["starost"]

            if "status_boravka" in podaci:
                boravak.status_boravka = podaci["status_boravka"]

            if "opis" in podaci:
                boravak.opis = podaci["opis"]

        return jsonify({"message": "Boravak ažuriran"}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 400



@app.route("/boravak/<int:id>", methods=["DELETE"])
def obrisi_boravak(id):
    try:
        with orm.db_session:
            boravak = Boravak.get(id=id)

            if boravak is None:
                return jsonify({"error": "Boravak nije pronađen"}), 404

            boravak.delete()

        return jsonify({"message": "Boravak obrisan"}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/obrisi/<int:id>")
def obrisi_preko_web(id):
    try:
        with orm.db_session:
            boravak = Boravak.get(id=id)

            if boravak is None:
                return "Boravak nije pronađen", 404

            boravak.delete()

        return redirect("/")

    except Exception as e:
        return str(e), 400



@app.route("/dodaj", methods=["POST"])
def dodaj_preko_web():
    try:
        ime_macke = request.form["ime_macke"]
        pasmina = request.form["pasmina"]
        spol = request.form["spol"]
        starost = int(request.form["starost"])

        datum_dolaska = date.fromisoformat(request.form["datum_dolaska"])

        datum_odlaska = None
        if request.form.get("datum_odlaska"):
            datum_odlaska = date.fromisoformat(request.form["datum_odlaska"])

        danas = date.today()

        if datum_dolaska > danas:
            status_boravka = "Nadolazeći"
        elif datum_odlaska is not None and datum_odlaska < danas:
            status_boravka = "Završen"
        else:
            status_boravka = "Aktivan"
        opis = request.form.get("opis")

        with orm.db_session:
            Boravak(
                ime_macke=ime_macke,
                pasmina=pasmina,
                spol=spol,
                starost=starost,
                datum_dolaska=datum_dolaska,
                datum_odlaska=datum_odlaska,
                status_boravka=status_boravka,
                opis=opis
            )

        return redirect("/")

    except Exception as e:
        return str(e), 400


@app.route("/uredi/<int:id>", methods=["GET", "POST"])
def uredi_preko_web(id):
    with orm.db_session:
        boravak = Boravak.get(id=id)

        if boravak is None:
            return "Boravak nije pronađen", 404

        if request.method == "POST":
            boravak.ime_macke = request.form["ime_macke"]
            boravak.pasmina = request.form["pasmina"]
            boravak.spol = request.form["spol"]
            boravak.starost = int(request.form["starost"])
            boravak.datum_dolaska = date.fromisoformat(request.form["datum_dolaska"])

            if request.form.get("datum_odlaska"):
                boravak.datum_odlaska = date.fromisoformat(request.form["datum_odlaska"])
            else:
                boravak.datum_odlaska = None

            danas = date.today()

            if boravak.datum_dolaska > danas:
                boravak.status_boravka = "Nadolazeći"
            elif boravak.datum_odlaska is not None and boravak.datum_odlaska < danas:
                boravak.status_boravka = "Završen"
            else:
                boravak.status_boravka = "Aktivan"
            boravak.opis = request.form.get("opis")

            return redirect("/")

        podaci = {
            "id": boravak.id,
            "ime_macke": boravak.ime_macke,
            "pasmina": boravak.pasmina,
            "spol": boravak.spol,
            "starost": boravak.starost,
            "datum_dolaska": boravak.datum_dolaska,
            "datum_odlaska": boravak.datum_odlaska,
            "status_boravka": boravak.status_boravka,
            "opis": boravak.opis
        }

    return render_template("uredi.html", boravak=podaci)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)