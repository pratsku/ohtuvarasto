# Suunnittelun ja toteutuksen kokemukset

Aloitin tehtävän pyytämällä Copilotia tekemään suunnitelman ennen koodin kirjoittamista. Ensimmäisessä suunnitelmassa käytiin läpi parserin toteutus, testien tekeminen ja AND- ja OR-operaattorien käsittely. Pyysin Copilotia tarkentamaan suunnitelmaa niin, että parseri toteutetaan omaan `parser.py`-tiedostoon. Lisäksi halusin, että kaksi tehtävän esimerkkiä testataan erikseen NHL-pelaajadatalla.

Copilot noudatti suunnitelmaa hyvin. Se loi parserin ja testit sekä käytti olemassa olevaa QueryBuilder-luokkaa. Se myös käsitteli AND-operaattorin OR-operaattoria vahvempana. Kaikki seitsemän yksikkötestiä menivät läpi, ja molemmat tehtävän esimerkit palauttivat oikeat pelaajamäärät.

Koodi on mielestäni melko selkeää ja ymmärrettävää. Parserin toiminta on erotettu omaksi tiedostoksi eikä olemassa olevaa matcher-logiikkaa tarvinnut toteuttaa uudelleen.

Opin tehtävän aikana, kuinka tärkeää on suunnitella toteutus ennen koodaamista. Tekoälyn tekemää suunnitelmaa kannattaa tarkastella ja tarkentaa ennen toteutuksen aloittamista. Opin lisäksi lisää AND- ja OR-operaattorien etusijasta.