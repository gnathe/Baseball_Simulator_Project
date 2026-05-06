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
import random

class League:

    def __init__(self):
        #self.teams = {[{}]}
        self.teams = {}

    def simulate_game(self, team1_name, team2_name):
        team1 = self.teams[team1_name]
        team2 = self.teams[team2_name]

        team1_score = random.randint(0, 10)
        team2_score = random.randint(0, 10)

        while team1_score == team2_score:
            team1_score = random.randint(0, 10)
            team2_score = random.randint(0, 10)

        if team1_score > team2_score:
            team1.wins += 1
            team2.losses += 1
            winner = team1
        else:
            team2.wins += 1
            team1.losses += 1
            winner = team2

        print(f"{team1.name}: {team1_score}")
        print(f"{team2.name}: {team2_score}")
        print(f"Winner: {winner.name}")
    
    def simulate_season(self):
        team_names = list(self.teams.keys())

        for i in range(len(team_names)):
            for j in range(i + 1, len(team_names)):
                self.simulate_game(team_names[i], team_names[j])
                print()
    
    def print_standings(self):
        teams = list(self.teams.values())

        teams.sort(key=lambda team: team.wins, reverse=True) #lambda function

        print("Standings:")
        rank = 1
        for team in teams:
            print(f"{rank}. {team.name}: {team.wins}-{team.losses}")
            rank += 1
    
    def print_roster(self, team_name):
        if team_name not in self.teams:
            print("Team not found.")
            return

        team = self.teams[team_name]

        print(f"\n{team.name} Roster")

        for position in team.players:
            print(f"\n{position}:")
            for player in team.players[position]:
                print(player)

    def drop_player(self, team_name, player_name):
        if team_name not in self.teams:
            print("Team not found.")
            return

        player = self.teams[team_name].remove_player(player_name)

        if player is None:
            print("Player not found.")
        else:
            print(f"{player.name} was dropped from {team_name}.")

    def trade_players(self, team1_name, player1_name, team2_name, player2_name):
        if team1_name not in self.teams or team2_name not in self.teams:
            print("One or both teams were not found.")
            return

        team1 = self.teams[team1_name]
        team2 = self.teams[team2_name]

        player1, position1 = team1.find_player(player1_name)
        player2, position2 = team2.find_player(player2_name)

        if player1 is None or player2 is None:
            print("One or both players were not found.")
            return

        team1.remove_player(player1_name)
        team2.remove_player(player2_name)

        team1.add_player(position2, player2)
        team2.add_player(position1, player1)

        print(f"Trade complete!")
        print(f"{team1.name} received {player2.name}")
        print(f"{team2.name} received {player1.name}")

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



                
                
                



                
                

