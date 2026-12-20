from kivi_paperi_sakset import KiviPaperiSakset


class KPSPelaajaVsPelaaja(KiviPaperiSakset):
    def _toisen_pelaajan_siirto(self):
        return input("Toisen pelaajan siirto: ")
