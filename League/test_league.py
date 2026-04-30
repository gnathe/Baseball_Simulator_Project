# Testing the League Class!

import unittest
from league import League

class TestLeague(unittest.TestCase):
    
    def test_load_team():

        league = League()
        
        league.load_team("modified_players.csv", "The Valen Island Villains")
        print(league.teams)


if __name__ == '__main__':
    # Run tests
    unittest.main()

        