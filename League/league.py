from Player.Pitchers.starting_pitcher import StartingPitcher
from Player.Pitchers.relief_pitcher import ReliefPitcher
from Player.PositionPlayer.Infielders.catcher import Catcher
from Player.PositionPlayer.Infielders.first_baseman import FirstBaseman
from Player.PositionPlayer.Infielders.second_baseman import SecondBaseman
from Player.PositionPlayer.Infielders.shortstop import Shortstop
from Player.PositionPlayer.Infielders.third_baseman import ThirdBaseman
from Player.PositionPlayer.Outfielders.center_fielder import CenterFielder
from Player.PositionPlayer.Outfielders.left_fielder import LeftFielder
from Player.PositionPlayer.Outfielders.right_fielder import RightFielder
from League.team import Team

class League:

    def __init__(self):
        #self.teams = {[{}]}
        self.teams = {}

    def simulate_game(self, team1, team2):
        pass

    def load_team(self, filename, team_name):

        found = False
        with open(filename, "r") as f:
            for line in f:

                line = line.strip()
                
                if line == team_name:
                    found = True
                    self.teams[team_name] = Team(team_name)
                    continue

                if found and line == "":
                    print(parts)
                    break

                if found:
                    parts = line.split(",")
                    parts = [part.strip() for part in parts] #list comprehension
                    if "SP" in parts:
                        self.teams[team_name].players["Starting Pitchers"].append(StartingPitcher(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                    elif "RP" in parts:
                        self.teams[team_name].players["Relief Pitchers"].append(ReliefPitcher(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                    elif "C" in parts:
                        self.teams[team_name].players["Catchers"].append(Catcher(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                    elif "1B" in parts:
                        self.teams[team_name].players["1st Basemen"].append(FirstBaseman(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                    elif "2B" in parts:
                        self.teams[team_name].players["2nd Basemen"].append(SecondBaseman(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                    elif "SS" in parts:
                        self.teams[team_name].players["Shortstops"].append(Shortstop(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                    elif "3B" in parts:
                        self.teams[team_name].players["3rd Basemen"].append(ThirdBaseman(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                    elif "CF" in parts:
                        self.teams[team_name].players["Center Fielders"].append(CenterFielder(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                    elif "LF" in parts:
                        self.teams[team_name].players["Left Fielders"].append(LeftFielder(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                    elif "RF" in parts:
                        self.teams[team_name].players["Right Fielders"].append(RightFielder(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))

    def new_function():
        pass



                
                
                



                
                

