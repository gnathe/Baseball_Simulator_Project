from starting_pitcher import StartingPitcher
from relief_pithcer import ReliefPitcher
from catcher import Catcher
from first_baseman import FirstBaseman
from second_baseman import SecondBaseman
from shortstop import Shortstop
from third_baseman import ThirdBaseman
from center_fielder import Centerfielder
from left_fielder import LeftFielder
from right_fielder import RightFielder

class League:

    def __init__(self):
        #self.teams = {[{}]}
        self.teams = {}

    def load_team(self, filename, team_name):

        found = False
        with open(filename, "r") as f:
            for line in f:

                line = line.strip()
                
                if line == team_name:
                    self.teams[team_name] = Team(line)
                    self.teams[team_name]["Starting Pitchers"] = []
                    self.teams[team_name]["Relief Pitchers"] = []
                    self.teams[team_name]["Catchers"] = []
                    self.teams[team_name]["1st Basemen"] = []
                    self.teams[team_name]["2nd Basemen"] = []
                    self.teams[team_name]["Shortstops"] = []
                    self.teams[team_name]["3rd Basemen"] = []
                    self.teams[team_name]["Center Fielders"] = []
                    self.teams[team_name]["Left Fielders"] = []
                    self.teams[team_name]["Right Fielders"] = []

                if found:
                    while line != "":
                        parts = line.split(",")
                        if "SP" in parts:
                            self.teams[team_name]["Starting Pitchers"].append(StartingPitcher(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                        elif "RP" in parts:
                            self.teams[team_name]["Relief Pitchers"].append(ReliefPitcher(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                        elif "C" in parts:
                            self.teams[team_name]["Catchers"].append(Catcher(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                        elif "1B" in parts:
                            self.teams[team_name]["1st Basemen"].append(FirstBaseman(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                        elif "2B" in parts:
                            self.teams[team_name]["2nd Basemen"].append(SecondBaseman(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                        elif "SS" in parts:
                            self.teams[team_name]["Shorstops"].append(Shortstop(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                        elif "3B" in parts:
                            self.teams[team_name]["3rd Basemen"].append(ThirdBaseman(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                        elif "CF" in parts:
                            self.teams[team_name]["Center Fielders"].append(Centerfielder(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                        elif "LF" in parts:
                            self.teams[team_name]["Left Fielders"].append(LeftFielder(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))
                        elif "RF" in parts:
                            self.teams[team_name]["Right Fielders"].append(RightFielder(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6], parts[7], parts[8]))


                

                
                
                



                
                

