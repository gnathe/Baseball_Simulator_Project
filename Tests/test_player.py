import unittest
from Player.player import Player
from Player.Pitchers.starting_pitcher import StartingPitcher
from Player.PositionPlayer.Infielders.first_baseman import FirstBaseman

class TestPlayer(unittest.TestCase):

    def test_polymorphic_get_player_stats(self):
        sp = StartingPitcher("A", "SP", "#1", "$1000000", 67, 43, 98, 84)
        fb = FirstBaseman("B", "FB", "#2", "$500000", 83, 49, 12, 99)

        sp_stats = sp.get_player_stats()
        fb_stats = fb.get_player_stats()

        self.assertNotEqual(sp_stats, fb_stats)

if __name__ == "__main__":
    unittest.main()