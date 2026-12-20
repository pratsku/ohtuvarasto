from kps_pelaaja_vs_tekoaly import KPSPelaajaVsTekoaly
from tekoaly import Tekoaly


class KPSTekoaly(KPSPelaajaVsTekoaly):
    def __init__(self):
        super().__init__(Tekoaly())
