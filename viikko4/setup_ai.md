1. Toistuvat koodit siirrettiin setUp()-funktioon, jonka ansiosta testikoodi on nyt helpommin luettavissa. Myös yhteiset mock-objektit on erotettu skenaariokohtaisista vaiheista.

2. Ei muuttanut. Testien toiminnallisuus ja väitteet näyttävät pysyneen ennallaan, mukaan lukien assert_called_with-tarkistukset.

3. Korjauksia tai jatkotoimenpiteitä ei tarvittu. Tarkistin ja varmistin vain testitiedoston.