from abc import ABC, abstractmethod

from tuomari import Tuomari


class KiviPaperiSakset(ABC):
    def pelaa(self):
        tuomari = Tuomari()

        ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
        tokan_siirto = self._toisen_pelaajan_siirto()

        while self._kirjaa_siirron(ekan_siirto, tokan_siirto, tuomari):
            print(tuomari)

            ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
            tokan_siirto = self._toisen_pelaajan_siirto()
            self._siirron_jalkeen(ekan_siirto)

        print("Kiitos!")
        print(tuomari)

    def pelaa_kierros(self, ekan_siirto, tuomari, tokan_siirto=None):
        tokan_siirto = self._toisen_pelaajan_siirto(tokan_siirto)
        kelvollinen = self._kirjaa_siirron(ekan_siirto, tokan_siirto, tuomari)
        if kelvollinen:
            self._siirron_jalkeen(ekan_siirto)

        return tokan_siirto, kelvollinen

    @abstractmethod
    def _toisen_pelaajan_siirto(self, siirto=None):
        pass

    def _kirjaa_siirron(self, ekan_siirto, tokan_siirto, tuomari):
        if not self._onko_ok_siirto(ekan_siirto) or not self._onko_ok_siirto(tokan_siirto):
            return False

        tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
        return True

    def _siirron_jalkeen(self, ekan_siirto):
        _ = ekan_siirto

    def _onko_ok_siirto(self, siirto):
        return siirto == "k" or siirto == "p" or siirto == "s"
