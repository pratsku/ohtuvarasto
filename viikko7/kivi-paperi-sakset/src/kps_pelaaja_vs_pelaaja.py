from kivi_paperi_sakset import KiviPaperiSakset


class KPSPelaajaVsPelaaja(KiviPaperiSakset):
    def _toisen_pelaajan_siirto(self, siirto=None):
        if siirto is not None:
            return siirto

        return input("Toisen pelaajan siirto: ")
