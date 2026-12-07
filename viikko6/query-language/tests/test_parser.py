import unittest

from parser import parse
from player import Player
from query_builder import QueryBuilder


class TestParser(unittest.TestCase):
    def setUp(self):
        self.players = [
            Player("NYR One", "NYR", 10, 5),
            Player("NYR Two", "NYR", 15, 8),
            Player("NYR Three", "NYR", 19, 3),
            Player("PHI One", "PHI", 4, 10),
            Player("PHI Two", "PHI", 8, 15),
            Player("PHI Three", "PHI", 2, 20),
            Player("PHI Four", "PHI", 9, 10),
            Player("EDM One", "EDM", 30, 25),
            Player("EDM Two", "EDM", 25, 25),
            Player("EDM Three", "EDM", 40, 10),
            Player("EDM Four", "EDM", 20, 30),
            Player("EDM Five", "EDM", 35, 20),
            Player("PIT One", "PIT", 5, 5),
        ]

    def _matching_players(self, matcher):
        return [player for player in self.players if matcher.test(player)]

    def test_team_predicate(self):
        matcher = parse("team = NYR")
        self.assertEqual(
            ["NYR One", "NYR Two", "NYR Three"],
            [player.name for player in self._matching_players(matcher)]
        )

    def test_numeric_predicates(self):
        at_least_matcher = parse("goals >= 15")
        fewer_than_matcher = parse("goals < 10")

        self.assertEqual(
            ["NYR Two", "NYR Three", "EDM One", "EDM Two", "EDM Three",
             "EDM Four", "EDM Five"],
            [player.name for player in self._matching_players(at_least_matcher)]
        )
        self.assertEqual(
            ["PHI One", "PHI Two", "PHI Three", "PHI Four", "PIT One"],
            [player.name for player in self._matching_players(fewer_than_matcher)]
        )

    def test_and_has_higher_precedence_than_or(self):
        matcher = parse(
            "team = PHI or team = EDM and assists >= 25"
        )

        self.assertEqual(
            ["PHI One", "PHI Two", "PHI Three", "PHI Four",
             "EDM One", "EDM Two", "EDM Four"],
            [player.name for player in self._matching_players(matcher)]
        )

    def test_first_required_example_matches_query_builder(self):
        query = "team = NYR and goals >= 10 and goals < 20"
        expected = QueryBuilder().plays_in("NYR") \
            .has_at_least(10, "goals") \
            .has_fewer_than(20, "goals") \
            .build()

        actual_players = self._matching_players(parse(query))
        expected_players = self._matching_players(expected)

        self.assertEqual(3, len(actual_players))
        self.assertEqual(expected_players, actual_players)

    def test_second_required_example_matches_query_builder(self):
        query = (
            "team = PHI and assists >= 10 and goals < 10 "
            "or team = EDM and points >= 50"
        )
        phi_group = QueryBuilder().plays_in("PHI") \
            .has_at_least(10, "assists") \
            .has_fewer_than(10, "goals") \
            .build()
        edm_group = QueryBuilder().plays_in("EDM") \
            .has_at_least(50, "points") \
            .build()
        expected = QueryBuilder().one_of(phi_group, edm_group).build()

        actual_players = self._matching_players(parse(query))
        expected_players = self._matching_players(expected)

        self.assertEqual(9, len(actual_players))
        self.assertEqual(expected_players, actual_players)

    def test_invalid_queries_raise_value_error(self):
        invalid_queries = [
            "",
            "team =",
            "team = NYR and",
            "and team = NYR",
            "team = NYR or or goals >= 1",
            "goals = 10",
            "unknown >= 1",
            "goals >= ten",
            "team >= NYR",
            "team = NYR @",
        ]

        for query in invalid_queries:
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)

    def test_points_attribute_is_supported(self):
        matcher = parse("points >= 50")

        self.assertEqual(
            ["EDM One", "EDM Two", "EDM Three", "EDM Four", "EDM Five"],
            [player.name for player in self._matching_players(matcher)]
        )


if __name__ == "__main__":
    unittest.main()
