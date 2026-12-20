from kps_pelaaja_vs_tekoaly import KPSPelaajaVsTekoaly
from tekoaly_parannettu import TekoalyParannettu


class KPSParempiTekoaly(KPSPelaajaVsTekoaly):
    def __init__(self):
        super().__init__(TekoalyParannettu(10))

    def _siirron_jalkeen(self, ekan_siirto):
        self._tekoaly.aseta_siirto(ekan_siirto)
