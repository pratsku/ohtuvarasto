from dataclasses import dataclass
from uuid import uuid4

from flask import Flask, abort, redirect, render_template, request, url_for

from kps_tehdas import luo_peli
from tuomari import Tuomari
from kivi_paperi_sakset import KiviPaperiSakset


app = Flask(__name__)

PELI_MUODOT = {
    "a": "Pelaaja vastaan pelaaja",
    "b": "Pelaaja vastaan tekoäly",
    "c": "Pelaaja vastaan parannettu tekoäly",
}
SIIRROT = {"k": "kivi", "p": "paperi", "s": "sakset"}
VOITTOON_TARVITTAVAT_PISTEET = 3
VOITON_MARGINAALI = 2


@dataclass
class Pelitila:
    pelimuoto: str
    peli: KiviPaperiSakset
    tuomari: Tuomari
    edellinen_kierros: dict | None = None
    virhe: str | None = None
    lopputulos: str | None = None

    @property
    def valmis(self):
        return self.lopputulos is not None


pelit = {}


@app.get("/")
def etusivu():
    return render_template("index.html", pelimuodot=PELI_MUODOT, peli=None)


@app.post("/uusi-peli")
def uusi_peli():
    pelimuoto = request.form.get("pelimuoto", "")
    peli = luo_peli(pelimuoto)
    if peli is None:
        abort(400)

    peli_id = uuid4().hex
    pelit[peli_id] = Pelitila(pelimuoto, peli, Tuomari())
    return redirect(url_for("pelisivu", peli_id=peli_id))


@app.get("/peli/<peli_id>")
def pelisivu(peli_id):
    peli = pelit.get(peli_id)
    if peli is None:
        abort(404)

    return render_template("index.html", pelimuodot=PELI_MUODOT, peli=peli)


@app.post("/peli/<peli_id>/siirto")
def pelaa_siirto(peli_id):
    peli = pelit.get(peli_id)
    if peli is None:
        abort(404)
    if peli.valmis:
        return redirect(url_for("pelisivu", peli_id=peli_id))

    ekan_siirto = request.form.get("ekan_siirto", "")
    tokan_siirto = request.form.get("tokan_siirto")
    if peli.pelimuoto == "a" and tokan_siirto is None:
        peli.virhe = "Valitse toisen pelaajan siirto."
        return redirect(url_for("pelisivu", peli_id=peli_id))

    pisteet_ennen = (
        peli.tuomari.ekan_pisteet,
        peli.tuomari.tokan_pisteet,
        peli.tuomari.tasapelit,
    )
    tokan_siirto, kelvollinen = peli.peli.pelaa_kierros(
        ekan_siirto, peli.tuomari, tokan_siirto
    )
    if not kelvollinen:
        peli.virhe = "Valitse kelvollinen siirto."
        return redirect(url_for("pelisivu", peli_id=peli_id))

    if peli.tuomari.tasapelit > pisteet_ennen[2]:
        tulos = "Tasapeli"
    elif peli.tuomari.ekan_pisteet > pisteet_ennen[0]:
        tulos = "Pelaaja 1 voitti kierroksen"
    elif peli.pelimuoto == "a":
        tulos = "Pelaaja 2 voitti kierroksen"
    else:
        tulos = "Tietokone voitti kierroksen"

    peli.edellinen_kierros = {
        "ekan_siirto": SIIRROT[ekan_siirto],
        "tokan_siirto": SIIRROT[tokan_siirto],
        "tulos": tulos,
    }
    peli.virhe = None

    if (
        peli.tuomari.ekan_pisteet >= VOITTOON_TARVITTAVAT_PISTEET
        and peli.tuomari.ekan_pisteet - peli.tuomari.tokan_pisteet >= VOITON_MARGINAALI
    ):
        peli.lopputulos = "Pelaaja 1 voitti pelin."
    elif (
        peli.tuomari.tokan_pisteet >= VOITTOON_TARVITTAVAT_PISTEET
        and peli.tuomari.tokan_pisteet - peli.tuomari.ekan_pisteet >= VOITON_MARGINAALI
    ):
        peli.lopputulos = "Pelaaja 2 voitti pelin."

    return redirect(url_for("pelisivu", peli_id=peli_id))


if __name__ == "__main__":
    app.run(port=5001)
