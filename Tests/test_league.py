# Testing the League Class!

import unittest
from League.league import League
from League.team import Team

class TestLeague(unittest.TestCase):
    
    def test_load_team(self):

        league = League()

        league.load_team("Data/modified_players.csv", "The Valen Island Villains")
        team = league.teams["The Valen Island Villains"]

        print(team.name)

        print(len(team.players["Starting Pitchers"]))
        print(len(team.players["Relief Pitchers"]))
        print(len(team.players["Catchers"]))
        print(len(team.players["1st Basemen"]))
        print(len(team.players["2nd Basemen"]))
        print(len(team.players["3rd Basemen"]))
        print(len(team.players["Shortstops"]))
        print(len(team.players["Center Fielders"]))
        print(len(team.players["Right Fielders"]))
        print(len(team.players["Left Fielders"]))

if __name__ == '__main__':
    # Run tests
    unittest.main()

        