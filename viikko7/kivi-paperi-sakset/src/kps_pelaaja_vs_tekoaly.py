from kivi_paperi_sakset import KiviPaperiSakset


class KPSPelaajaVsTekoaly(KiviPaperiSakset):
    def __init__(self, tekoaly):
        self._tekoaly = tekoaly

    def _toisen_pelaajan_siirto(self, siirto=None):
        siirto = self._tekoaly.anna_siirto()
        print(f"Tietokone valitsi: {siirto}")
        return siirto
