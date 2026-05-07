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
from Exceptions.exceptions import TeamNotFoundError
from Exceptions.exceptions import PlayerNotFoundError
from Exceptions.exceptions import InvalidGameError
import random

#Controller/Manager class
class League:

    def __init__(self):
        """
        Instantiates an instance of the League class with an empty dictionary
        """
        #self.teams = {[{}]}
        self.teams = {}

    def simulate_game(self, team1_name, team2_name):
        """
        Simulates a game with two teams by using random to get a score and prints 
        out the score for each team, followed by the winner

        Parameters:
            team1_name: (str) a name of a team
            team2_name: (str) a name of a team
        """

        if team1_name not in self.teams or team2_name not in self.teams:
            raise TeamNotFoundError("One or both teams could not be found")
        
        elif team1_name == team2_name:
            raise InvalidGameError("Team cannot play against itself")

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
        """
        Uses the simulate_game() method so as to have every team play 
        every other team once. This will print out the results of 
        every game, followed by the winner and then print a new line
        to clearly seperate each game. 
        """

        team_names = list(self.teams.keys())

        if len(team_names) < 2:
            raise InvalidGameError("Cannot play games with less than 2 teams")

        for i in range(len(team_names)):
            for j in range(i + 1, len(team_names)):
                self.simulate_game(team_names[i], team_names[j])
                print()
    
    def print_standings(self):
        """
        This prints the current standings of each team, followed by their 
        ranking within all the teams. Using a recursive merge sort, the teams are sorted
        from most amount of wins to least amount. 
        """
        teams = list(self.teams.values())
        sorted_teams = self.merge_sort_standings(teams)

        print("\nLEAGUE STANDINGS")
        print("-" * 30)

        for i, team in enumerate(sorted_teams, start=1):
            print(f"{i}. {team.name} ({team.wins}-{team.losses})")


    def merge_sort_standings(self, teams):
            '''
            This takes a list of teams, and recursively splits it into halves until each half is of size 1.
            Once it reaches size one, it uses merge() to put the list back together, but sorted by the number
            of wins.

            Parameters:
                teams: (lst) a list of team objects

            Returns:
                a fully sorted list by number of wins
            '''
            # Base case
            if len(teams) <= 1:
                return teams

            # Split the list into two halves
            mid = len(teams) // 2
            left_half = teams[:mid]
            right_half = teams[mid:]

            # Recursively sort both halves
            left_sorted = self.merge_sort_standings(left_half)
            right_sorted = self.merge_sort_standings(right_half)

            # Merge the sorted halves
            return self.merge(left_sorted, right_sorted)
    

    def merge(self, left, right):
            '''
            This takes two halves of a list, split and given by merge_sort_standings(),
            and compares teams by the number of wins, appending the team with the greater number of
            wins. This function gets called by the recursive case of merge_sort_standings(), ultimately
            checking all teams for a fully sorted list of standings.

            Parameters:
                left: (lst) the left half of the list, split by merge_sort_standings()
                right: (lst) the right half of the list, split by merge_sort_standings()

            Returns:
                merged: (lst) the sorted list
            '''
            merged = []
            i = 0
            j = 0

            # Compare teams by wins
            while i < len(left) and j < len(right):
                if left[i].wins >= right[j].wins:
                    merged.append(left[i])
                    i += 1
                else:
                    merged.append(right[j])
                    j += 1

            # Add remaining teams
            while i < len(left):
                merged.append(left[i])
                i += 1

            while j < len(right):
                merged.append(right[j])
                j += 1

            return merged
    
    def print_roster(self, team_name):
        """
        This method takes in a team name and prints out every player 
        within that team. It organizes each position when printing 
        to help with clarity when reading the roster. 

        Parameters:
            team_name: (str) a name of a team
        """
        if team_name not in self.teams:
            raise TeamNotFoundError("Team name not found")

        team = self.teams[team_name]

        print(f"\n{team.name} Roster")

        for position in team.players:
            print(f"\n{position}:")
            for player in team.players[position]:
                print(player)

    def drop_player(self, team_name, player_name):
        """
        Given a team, and a player this method removes a player from that team. If 
        a player or team is not found, then nothing is changed

        Parameters:
            team_name: (str) a name of a team
            player_name: (str) a name of a player

        Returns:
            Returns with no argument if a team or player is not found, otherwise nothing is returned
        """
        if team_name not in self.teams:
            raise TeamNotFoundError("Team name not found")

        player = self.teams[team_name].remove_player(player_name)

        if player is None:
            raise PlayerNotFoundError("Player not found")
        else:
            print(f"{player.name} was dropped from {team_name}.")
        self.check_invariants()

    def trade_players(self, team1_name, player1_name, team2_name, player2_name):
        """
        This method trades a player to another team, receiving a player in return given 
        the team name and player name, and the team nam and player name of another team.

        Parameters:
            team1_name: (str) a name of a team
            player1_name: (str) a name of a player on team1_name
            team2_name: (st) a name of a team
            player2_name: (str) a name of a player on team2_name

        Returns:
            Returns with no argument if a team/player isn't found, otherwise nothing is returned
        """
        if team1_name not in self.teams or team2_name not in self.teams:
            raise TeamNotFoundError("One or both teams could not be found")

        team1 = self.teams[team1_name]
        team2 = self.teams[team2_name]

        player1, position1 = team1.find_player(player1_name)
        player2, position2 = team2.find_player(player2_name)

        if player1 is None or player2 is None:
            raise PlayerNotFoundError("One or both players were not found.")
            
        team1.remove_player(player1_name)
        team2.remove_player(player2_name)

        team1.add_player(position2, player2)
        team2.add_player(position1, player1)

        player1.team = team2_name
        player2.team = team1_name

        print(f"Trade complete!")
        print(f"{team1.name} received {player2.name}")
        print(f"{team2.name} received {player1.name}")
        self.check_invariants()

    def search_player(self, player_name):
        '''
        Searches for a player in the league and prints them (their string method)

        Parameters:
            player_name: (str) the name of the player the user is searching for

        Returns:
            player: (Player) the player object of the player searched for
        '''

        for team in self.teams.values():

            for position in team.players:

                for player in team.players[position]:

                    if player.name.lower() == player_name.lower():

                        print("\nPLAYER FOUND")
                        print(player)

                        return player

        raise PlayerNotFoundError("Player not found.")
    
    def get_all_stars(self):
        '''
        computes a list of all the players in the league that are "all stars" (have player
        ratings above  90).

        Returns:
            all_stars: (lst) the list of player objects with player ratings over 90
        '''
        all_stars = [
            player
            for team in self.teams.values()
            for position in team.players
            for player in team.players[position]
            if player.is_star()
        ] #list comprehension

        all_stars.sort(key=lambda player: player.get_rating(), reverse=True) #lambda 

        return all_stars
    
    
    def get_overpaid_players(self):
        '''
        Computes a list of all players in the league deemed "overpayed" (which is itself calculated
        in the player class by a ratio of salary to player overall)

        Returns:
            a list of the overpaid players in the league
        '''
        return [
            player
            for team in self.teams.values()
            for position in team.players
            for player in team.players[position]
            if player.is_overpaid()
        ]
    
    def get_underpaid_players(self):
        '''
        Computes a list of all players in the league deemed "underpayed" (which is itself calculated
        in the player class by a ratio of salary to player overall)

        Returns:
            a list of the underpaid players in the league
        '''
        underpaid_players = []

        for team in self.teams.values():

            for position in team.players:

                for player in team.players[position]:

                    if player.is_underpaid():
                        underpaid_players.append(player)

        return underpaid_players

    def load_team(self, filename, team_name):
        """
        Loads a team from a .csv file given the file name, and team name and 
        makes it into a Team object, filling up the dictionary in Team holding
        all the players

        Parameters:
            filename: (str) the name of the .csv file
            team_name: (str) the name of the team desired to be loaded
        """
        found = False
        with open(filename, "r") as f:
            for line in f:

                line = line.strip()
                
                if line == team_name:
                    found = True
                    self.teams[team_name] = Team(team_name)
                    continue

                if found and line == "":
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
        self.check_invariants()

    def check_invariants(self):
        '''
        This checks to make sure that all players have exactly one team, and that the
        player is stored on the same team that their data says they are. Raises a ValueError
        if a discrepancy is caught (a player cannot be on two teams at once).
        '''
        for team in self.teams.values():

            for position in team.players:

                for player in team.players[position]:

                    if player.team != team.name:

                        raise ValueError(f"Invariant violated: {player.name} is on {team.name} but has team {player.team}.")

                
                
                



                
                

