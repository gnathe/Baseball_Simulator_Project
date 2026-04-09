from position_player import PositionPlayer

class Outfielder(PositionPlayer):

    def __init__(self, name, number, salary, team, speed, contact, power, throwing):
        
        """
        Instantiates an Outfielder object, with parameters from the PositionPlayer super class,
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
        
        super().__init__(name, number, salary, team, speed, contact, power, throwing)