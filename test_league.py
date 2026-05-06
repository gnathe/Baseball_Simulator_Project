# Testing the League Class!

import unittest
from League.league import League

class TestLeague(unittest.TestCase):
    
    def test_load_team(self):

        league = League()
        
        league.load_team("League/modified_players.csv", "The Valen Island Villains")
        print(league.teams)
        print(len(league.teams["The Valen Island Villains"]["Starting Pitchers"]))
        print(len(league.teams["The Valen Island Villains"]["Relief Pitchers"]))
        print(len(league.teams["The Valen Island Villains"]["Catchers"]))
        print(len(league.teams["The Valen Island Villains"]["1st Basemen"]))
        print(len(league.teams["The Valen Island Villains"]["2nd Basemen"]))
        print(len(league.teams["The Valen Island Villains"]["3rd Basemen"]))
        print(len(league.teams["The Valen Island Villains"]["Shortstops"]))
        print(len(league.teams["The Valen Island Villains"]["Center Fielders"]))
        print(len(league.teams["The Valen Island Villains"]["Right Fielders"]))
        print(len(league.teams["The Valen Island Villains"]["Left Fielders"]))

if __name__ == '__main__':
    # Run tests
    unittest.main()

        