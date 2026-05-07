from Player.pitcher import Pitcher

class ReliefPitcher(Pitcher):
    
    def __init__(self, name, team, number, salary, velocity, control, stamina, fielding):
        """
        Instantiates a ReliefPitcher object, with parameters from the Pitcher super class

        Parameters:
            name: (String) the name of the player
            number: (int) the number the player wears
            salary: (float) the salary/requested salary of the player
            team: (String) the name of the player's team, or "Free Agent"
            speed: (int) the player's speed skill number
            contact: (int) the player's contact skill number
            power: (int) the player's power skill number
            throwing: (int) the player's throwing skill number
        """        
        super().__init__(name, team, number, salary, velocity, control, stamina, fielding)
        self.position = "Relief Pitcher"

    def get_player_stats(self):
        super().get_player_stats()
        return f"Position: {self.position}"
    

    
