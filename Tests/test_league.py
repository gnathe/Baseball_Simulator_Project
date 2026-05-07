# Testing the League Class!

import unittest
from League.league import League
from League.team import Team

class MockTeam:
    def __init__(self, name, wins, losses=0):
        self.name = name
        self.wins = wins
        self.losses = losses

class TestLeague(unittest.TestCase):
    
    def test_load_team(self):

        league = League()

        league.load_team("Data/modified_players.csv", "Valen Island Villains")
        team = league.teams["Valen Island Villains"]

        self.assertEqual("Valen Island Villains", team.name)

        self.assertEqual(6, len(team.players["Starting Pitchers"]))
        self.assertEqual(7, len(team.players["Relief Pitchers"]))
        self.assertEqual(2, len(team.players["Catchers"]))
        self.assertEqual(2, len(team.players["1st Basemen"]))
        self.assertEqual(2, len(team.players["2nd Basemen"]))
        self.assertEqual(2, len(team.players["3rd Basemen"]))
        self.assertEqual(2, len(team.players["Shortstops"]))
        self.assertEqual(2, len(team.players["Center Fielders"]))
        self.assertEqual(2, len(team.players["Right Fielders"]))
        self.assertEqual(2, len(team.players["Left Fielders"]))

        print(team.players["Starting Pitchers"][0].team)

        league.load_team("Data/modified_players.csv", "Shadow Creek Shamrocks")

        league.simulate_season()
        league.print_standings()

    def test_merge_sort_normal(self):
        league = League()
        teams = [
            MockTeam("Sabercats", 10),
            MockTeam("Elks", 7),
            MockTeam("Mammoths", 15),
            MockTeam("Wolves", 3)
        ]

        sorted_teams = league.merge_sort_standings(teams)

        result = [team.name for team in sorted_teams]

        expected = [
            "Mammoths",
            "Sabercats",
            "Elks",
            "Wolves"
        ]

        self.assertEqual(result, expected)

    # 2. Already sorted input
    def test_merge_sort_already_sorted(self):
        league = League()
        teams = [
            MockTeam("A", 15),
            MockTeam("B", 12),
            MockTeam("C", 8),
            MockTeam("D", 4)
        ]

        sorted_teams = league.merge_sort_standings(teams)

        result = [team.name for team in sorted_teams]

        expected = ["A", "B", "C", "D"]

        self.assertEqual(result, expected)

    # 3. Reverse sorted input
    def test_merge_sort_reverse_sorted(self):
        league = League()
        teams = [
            MockTeam("A", 2),
            MockTeam("B", 5),
            MockTeam("C", 8),
            MockTeam("D", 12),
            MockTeam("E", 20)
        ]

        sorted_teams = league.merge_sort_standings(teams)

        result = [team.name for team in sorted_teams]

        expected = ["E", "D", "C", "B", "A"]

        self.assertEqual(result, expected)

    # 4. Teams with equal wins
    def test_merge_sort_equal_wins(self):
        league = League()
        teams = [
            MockTeam("A", 10),
            MockTeam("B", 10),
            MockTeam("C", 8)
        ]

        sorted_teams = league.merge_sort_standings(teams)

        result = [team.name for team in sorted_teams]

        expected = ["A", "B", "C"]

        self.assertEqual(result, expected)

    # 5. Empty league
    def test_merge_sort_empty_list(self):
        league = League()
        teams = []

        sorted_teams = league.merge_sort_standings(teams)

        self.assertEqual(sorted_teams, [])

    # 6. Single team
    def test_merge_sort_single_team(self):
        league = League()
        teams = [MockTeam("Sabercats", 12)]

        sorted_teams = league.merge_sort_standings(teams)

        self.assertEqual(len(sorted_teams), 1)
        self.assertEqual(sorted_teams[0].name, "Sabercats")
        self.assertEqual(sorted_teams[0].wins, 12)

    def test_simulate_game_same_team_invalid(self):
        league = League()

        league.teams["A"] = MockTeam("A", 5)
        league.teams["B"] = MockTeam("B", 5)

        with self.assertRaises(Exception):
            league.simulate_game("A", "A")

    def test_simulate_game_missing_team(self):
        league = League()

        league.teams["A"] = MockTeam("A", 5)

        with self.assertRaises(Exception):
            league.simulate_game("A", "DoesNotExist")

    def test_drop_player_invalid_team(self):
        league = League()

        with self.assertRaises(Exception):
            league.drop_player("FakeTeam", "AnyPlayer")

    def test_drop_nonexistent_player(self):
        league = League()

        league.teams["A"] = MockTeam("A", 5)

        with self.assertRaises(Exception):
            league.drop_player("A", "GhostPlayer")

    def test_trade_invalid_players(self):
        league = League()

        league.teams["A"] = MockTeam("A", 5)
        league.teams["B"] = MockTeam("B", 5)

        with self.assertRaises(Exception):
            league.trade_players(
                "A", "FakePlayer",
                "B", "AnotherFake"
            )

    def test_league_unique_team_keys(self):
        league = League()

        league.teams["A"] = MockTeam("A", 5)
        league.teams["A"] = MockTeam("A", 10)  # overwrite attempt

        self.assertEqual(len(league.teams), 1)
        self.assertEqual(league.teams["A"].wins, 10)

if __name__ == '__main__':
    # Run tests
    unittest.main()

        