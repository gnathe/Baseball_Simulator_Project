from pitcher import Pitcher

class ReliefPitcher(Pitcher):
    
    def __init__(self, name, number, salary, team, velocity, control, fielding, stamina):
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
        super().__init__(name, number, salary, team, velocity, control, fielding, stamina)
        self.position = "Relief Pitcher"

        def __str__(self):
            return f"{self.name} #{self.number}"

    
