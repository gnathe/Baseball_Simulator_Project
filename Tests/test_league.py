# Testing the League Class!

import unittest
from League.league import League
from League.team import Team

class TestLeague(unittest.TestCase):
    
    def test_load_team(self):

        league = League()

        league.load_team("Data/modified_players.csv", "The Valen Island Villains")
        team = league.teams["The Valen Island Villains"]

        self.assertEqual("The Valen Island Villains", team.name)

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

        league.load_team("Data/modified_players.csv", "The Shadow Creek Shamrocks")

        league.simulate_season()
        league.print_standings()

if __name__ == '__main__':
    # Run tests
    unittest.main()

        