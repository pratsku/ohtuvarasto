
import unittest
from unittest.mock import Mock

from kauppa import Kauppa
from tuote import Tuote


class TestKauppa(unittest.TestCase):

    def setUp(self):
        self.pankki_mock = Mock()
        self.viitegeneraattori_mock = Mock()
        self.viitegeneraattori_mock.uusi.return_value = 42

        self.varasto_mock = Mock()

        # product information
        self.tuotteet = {
            1: Tuote(1, "maito", 5),
            2: Tuote(2, "leipa", 3)
        }

        # available stock
        def varasto_saldo(tuote_id):
            if tuote_id == 1:
                return 10
            if tuote_id == 2:
                return 10
            if tuote_id == 3:
                return 0
            return 0

        def varasto_hae_tuote(tuote_id):
            return self.tuotteet.get(tuote_id)

        self.varasto_mock.saldo.side_effect = varasto_saldo
        self.varasto_mock.hae_tuote.side_effect = varasto_hae_tuote

        self.kauppa = Kauppa(
            self.varasto_mock,
            self.pankki_mock,
            self.viitegeneraattori_mock
        )

    # original test
    def test_maksettaessa_ostos_pankin_metodia_tilisiirto_kutsutaan(self):
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)
        self.kauppa.tilimaksu("pekka", "12345")

        self.pankki_mock.tilisiirto.assert_called()

    # correct payment with one product
    def test_maksettaessa_ostos_oikeilla_parametreilla(self):
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)
        self.kauppa.tilimaksu("pekka", "12345")

        self.pankki_mock.tilisiirto.assert_called_with(
            "pekka", 42, "12345", "33333-44455", 5
        )

    # two different products
    def test_kahden_eri_tuotteen_ostaminen(self):
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)
        self.kauppa.lisaa_koriin(2)
        self.kauppa.tilimaksu("pekka", "12345")

        self.pankki_mock.tilisiirto.assert_called_with(
            "pekka", 42, "12345", "33333-44455", 8
        )

    # two identical products
    def test_kahden_saman_tuotteen_ostaminen(self):
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)
        self.kauppa.lisaa_koriin(1)
        self.kauppa.tilimaksu("pekka", "12345")

        self.pankki_mock.tilisiirto.assert_called_with(
            "pekka", 42, "12345", "33333-44455", 10
        )

    # one available and one unavailable product
    def test_ostetaan_tuote_jota_on_varastossa_ja_tuote_joka_on_loppu(self):
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)
        self.kauppa.lisaa_koriin(3)
        self.kauppa.tilimaksu("pekka", "12345")

        self.pankki_mock.tilisiirto.assert_called_with(
            "pekka", 42, "12345", "33333-44455", 5
        )

    # starting a new purchase resets the previous purchase
    def test_aloita_asiointi_nollaa_edellisen_ostoksen(self):
        # first purchase: milk costs 5
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)
        self.kauppa.tilimaksu("pekka", "12345")

        # second purchase: bread costs 3
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(2)
        self.kauppa.tilimaksu("pekka", "12345")

        calls = self.pankki_mock.tilisiirto.call_args_list

        # check that both purchases were paid separately
        self.assertEqual(len(calls), 2)

        # first purchase costs 5
        self.assertEqual(calls[0].args[4], 5)

        # second purchase costs 3, not 8
        self.assertEqual(calls[1].args[4], 3)

    # a new reference number is generated for every payment
    def test_jokaiselle_maksutapahtumalle_generoidaan_uusi_viite(self):
        self.viitegeneraattori_mock.uusi.side_effect = [42, 43]

        # first purchase
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)
        self.kauppa.tilimaksu("pekka", "12345")

        # second purchase
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(2)
        self.kauppa.tilimaksu("pekka", "12345")

        # check that a new reference was requested for each payment
        self.assertEqual(
            self.viitegeneraattori_mock.uusi.call_count, 2
        )

        calls = self.pankki_mock.tilisiirto.call_args_list

        # check that the bank received different reference numbers
        self.assertEqual(calls[0].args[1], 42)
        self.assertEqual(calls[1].args[1], 43)

    # removing a product from the cart returns it to stock
    def test_tuote_poistetaan_korista(self):
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)
        self.kauppa.lisaa_koriin(1)
        self.kauppa.poista_korista(1)
        self.kauppa.tilimaksu("pekka", "12345")

        self.varasto_mock.palauta_varastoon.assert_called_once_with(
            self.tuotteet[1]
        )
        self.pankki_mock.tilisiirto.assert_called_with(
            "pekka", 42, "12345", "33333-44455", 0
        )

    # unknown products are treated as unavailable
    def test_tuntematon_tuote_ei_lisata_koriin(self):
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(4)
        self.kauppa.tilimaksu("pekka", "12345")

        self.varasto_mock.hae_tuote.assert_not_called()
        self.pankki_mock.tilisiirto.assert_called_with(
            "pekka", 42, "12345", "33333-44455", 0
        )

    # Tuote helper methods
    def test_tuotteen_hash_tasa_arvo_ja_merkkijono(self):
        tuote = self.tuotteet[1]
        saman_idn_tuote = Tuote(1, "jokin muu", 99)

        self.assertEqual(hash(tuote), hash(tuote.id))
        self.assertEqual(tuote, saman_idn_tuote)
        self.assertEqual(str(tuote), "maito")


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
