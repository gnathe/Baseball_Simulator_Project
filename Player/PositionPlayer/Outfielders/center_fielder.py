from Player.PositionPlayer.outfielder import Outfielder

class CenterFielder(Outfielder):

    def __init__(self, name, team, number, salary, speed, contact, power, fielding):
        
        """
        Instantiates a CenterFielder object, with parameters from the Outfielder super class,
        plus: speed, contact, power, throwing, and fielding

        Parameters:
            name: (String) the name of the player
            number: (int) the number the player wears
            salary: (float) the salary/requested salary of the player
            team: (String) the name of the player's team, or "Free Agent"
            speed: (int) the player's speed skill number
            contact: (int) the player's contact skill number
            power: (int) the player's power skill number
            throwing: (int) the player's throwing skill number
            fielding: (int) the player's fielding skill number
        """
        
        super().__init__(name, team, number, salary, speed, contact, power, fielding)
        self.position = "Center Fielder"