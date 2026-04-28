class Team():
    
    def __init__(self, name, player_list, salary_cap, current_salary, hitting_coach, pitching_coach, manager, wins, losses):
        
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
        self.player_list = player_list
        self.salary_cap = salary_cap
        self.current_salary = current_salary
        self.hitting_coach = hitting_coach
        self.pitching_coach = pitching_coach
        self.manager = manager
        self.wins = wins
        self.losses = losses
        self.starting_pitchers = []
        self.relief_pitchers = []
        self.catchers = []
        self.first_basemen = []
        self.second_basemen = []
        self.shortstop = []
        self.third_basemen = []
        self.right_fielders = []
        self.center_fielders = []
        self.left_fielders = []
        
    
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
        
    
def main():
    
    team = Team("The Sandhampton Sabercats", ["Joe", "Bill", "Bob"], 500, 450, "Dave", "Robert", "William", 10, 7)
    
    print(team)
    
main()