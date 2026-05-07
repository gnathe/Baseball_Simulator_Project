class Team():
    
    def __init__(self, name):
        
        '''
        Instantiates a Team object with the following parameters:
            name: (str) the name of the team
            player_list: (lst) a list of Player objects on the team
            salary_cap: (float) the maximum allowed team payroll
            current_salary: (float) the current team payroll
            hitting_coach: (obj) a HittingCoach object on the team
            pitching_coach: (obj) a PitchingCoach object on the team
            manager: (obj) a Manager object on the team
            wins: (int) the number of wins the team has on the season
            losses: (int) the number of losses the team has on the season
        '''
        
        self.name = name
        
        self.players = {
            "Starting Pitchers": [],
            "Relief Pitchers": [],
            "Catchers": [],
            "1st Basemen": [], 
            "2nd Basemen": [],
            "Shortstops": [],
            "3rd Basemen": [],
            "Center Fielders": [],
            "Left Fielders": [],
            "Right Fielders": []
        }

        self.wins = 0
        self.losses = 0

    def get_team_rating(self):
        """
        Return team rating of all the players divided by the total roster count of 29
        """
        rating = 0
        for position in self.players:
            for player in self.players[position]:
                rating += player.get_rating()

        return rating / 29
        
    def add_player(self, position, player):
        """
        Given a position and a player object, will add a player to that teams roster, if
        the position is in the players dictionary of the team as to prevent a key error. 

        Parameters:
            position: (str) the position of the player
            player: (Player) a player object 

        Returns:
            True if a player was successfully added, otherwise returns False
        """
        if position in self.players:
            self.players[position].append(player)
            return True
        return False

    def find_player(self, player_name):
        """
        Given a player name, will return the player and position of that player
        if it exists in self.players (a dictionary). 

        Parameters:
            player_name: (str) the name of the player

        Returns:
            the player and the position if it is found, otherwise None, None 
        """
        for position in self.players:
            for player in self.players[position]:
                if player.name == player_name:
                    return player, position
        return None, None

    def remove_player(self, player_name):
        """
        Removes a player of a team if that team exists.

        Parameters:
            player_name: (str) a name of a player

        Returns:
            player: the player removed
            None: if player is None (the player was not found)
        """
        player, position = self.find_player(player_name)

        if player is None:
            return None

        self.players[position].remove(player)
        return player
    
    def get_team_overall_rating(self):
        '''
        Gets the overall rating of a team by averaging the overall of all of its players.

        Returns:
            the average of all of the teams' players' overall ratings
        '''
        total = 0
        for position in self.players:
            for player in self.players[position]:
                total += player.get_rating()

        return total / 29

    def get_payroll(self):
        '''
        Calculates the total salary a team spends on all of its players combined

        Returns:
            total: (float) the sum of all player salaries on the team
        '''
        total = 0
        for position in self.players:
            for player in self.players[position]:
                total += player.get_salary()

        return total

    def get_best_player(self):
        '''
        Finds the player on the team with the highest overall rating and returns them

        Returns:
            best: (Player) the player on the team with the highest overall rating
        '''
        best = None
        for position in self.players:
            for player in self.players[position]:
                if best is None or player.get_rating() > best.get_rating():
                    best = player

        return best
    
    def get_worst_player(self):
        '''
        Finds the player on the team with the lowest overall rating and returns them

        Returns:
            worst: (Player) the player on the team with the lowest overall rating
        '''
        worst = None
        for position in self.players:
            for player in self.players[position]:
                if worst is None or player.get_rating() < worst.get_rating():
                    worst = player

        return worst
    
    def get_stars(self):
        '''
        Finds all the star players on a team (players with an overall over 90) and returns them in a list

        Returns:
            stars: (lst) the list of all the star players on the team
        '''
        stars = []
        for position in self.players:
            for player in self.players[position]:
                if player.is_star():
                    stars.append(player)

        return stars
    
    def get_overpaid_players(self):
        '''
        Finds all the overpaid players on the team and returns them in a list

        Returns:
            overpaid: (lst) the list of overpaid players on the team
        '''
        overpaid = []

        for position in self.players:
            for player in self.players[position]:
                if player.is_overpaid():
                    overpaid.append(player)

        return overpaid
    
    def get_underpaid_players(self):
        '''
        Finds all the underpaid players on the team and returns them in a list

        Returns:
            overpaid: (lst) the list of underpaid players on the team
        '''
        underpaid = []

        for position in self.players:
            for player in self.players[position]:
                if player.is_underpaid():
                    underpaid.append(player)

        return underpaid
    
    def print_team_summary(self):
        '''
        Prints out a summary of the team object, including:
        The Team Overall,
        The total payroll,
        the best player on the team,
        the worst player on the team,
        the number of star players on the team,
        and the team's win-loss record
        '''
        print(self.name + "\n")
        print(f"Overall Rating: {self.get_team_overall_rating():.2f}")
        print(f"Payroll: ${self.get_payroll()}\n")
        print(f"Best Player: {self.get_best_player()}")
        print(f"Worst Player: {self.get_worst_player()}")

        print(f"Star Players: {len(self.get_stars())}")

        print(f"Record {self.wins}-{self.losses}")


    def __str__(self):
        """
        The string representation of a team, printing out the name and their overall rating
        using a formatted string
        """
        return f"{self.name} | Overall rating: {self.get_team_rating():.2f} Salary: ${self.salary:.2f}"
        
