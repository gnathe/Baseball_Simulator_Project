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

        self.salary_cap = 0
        self.current_salary = 0
        self.wins = 0
        self.losses = 0

    def get_team_rating(self):
        """Return team rating of all the players divided by the total roster count of 29"""
        rating = 0
        for position in self.players:
            for player in self.players[position]:
                rating += player.get_rating()

        return rating / 29
        
    def __str__(self):
        lines = [
            f"=========={self.name}==========",
            f"Manager: {self.manager}",
            f"Coaches: {self.hitting_coach}, {self.pitching_coach}",
            f"Salary Cap: ${self.current_salary}/{self.salary_cap}",
            f"Record: {self.wins}-{self.losses}",
            "==========Players=========="
            ]
        for i in range(len(self.player_list)):
            lines.append(f"{i+1}. {self.player_list[i]}")
            
        return "\n".join(lines)
        
