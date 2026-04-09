from player import Player

class PositionPlayer(Player):

    def __init__(self, name, number, salary, team, speed, contact, power, throwing, fielding):
        """
        Instantiates a PositionPlayer object, with parameters from the Player super class,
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
        super().__init__(name, number, salary, team)
        self.speed = speed
        self.contact = contact
        self.power = power
        self.throwing = throwing
        self.fielding = fielding

    def get_speed(self):
        """Returns the speed skill number of a player as an integer"""
        return self.speed

    def get_contact(self):
        """Returns the contact skill number of a player as an integer"""
        return self.get_contact

    def get_power(self):
        """Returns the power skil number of a player as an integer"""
        return self.power

    def get_throwing(self):
        """Returns the throwing skill number of a player as an integer"""
        return self.throwing
    
    def get_fielding(self):
        """Returns the fielding skill number of a player as an integer"""
        return self.fielding

    def get_stats(self):
        """Not yet implemented"""
        pass


    