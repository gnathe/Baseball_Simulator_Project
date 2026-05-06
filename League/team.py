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
        #self.hitting_coach = hitting_coach
        #self.pitching_coach = pitching_coach
        #self.manager = manager
        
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
        """Return team rating of all the players divided by the total roster count of 29"""
        rating = 0
        for position in self.players:
            for player in self.players[position]:
                rating += player.get_rating()

        return rating / 29
        
    def add_player(self, position, player):
        if position in self.players:
            self.players[position].append(player)
            return True
        return False

    def find_player(self, player_name):
        for position in self.players:
            for player in self.players[position]:
                if player.name == player_name:
                    return player, position
        return None, None

    def remove_player(self, player_name):
        player, position = self.find_player(player_name)

        if player is None:
            return None

        self.players[position].remove(player)
        return player
    
    def __str__(self):
        return f"{self.name} | Overall rating: {self.get_team_rating():.2f}"
        
