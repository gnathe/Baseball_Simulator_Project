from Player.player import Player

class Pitcher(Player):
    
    def __init__(self, name, team, number, salary, velocity, control, stamina, fielding):
        """
        Instantiates a Pitcher object, with parameters from the Player super class,
        plus: velocity, control, fielding, stamina

        Parameters:
            name: (String) the name of the player
            number: (int) the number the player wears
            salary: (float) the salary/requested salary of the player
            team: (String) the name of the player's team, or "Free Agent"
            velocity: (int) the player's velocity skill number
            control: (int) the player's control skill number
            fielding: (int) the player's fielding skill number
            stamina: (int) the player's stamina skill number
        """
        super().__init__(name, team, number, salary)
        self.velocity = int(velocity)
        self.control = int(control)
        self.stamina = int(stamina)
        self.fielding = int(fielding)
    
    def get_velocity(self):
        """Returns the velocity skill number of a player as an integer"""
        return self.velocity

    def get_control(self):
        """Returns the control skill number of a player as an integer"""
        return self.control

    def get_fielding(self):
        """Returns the fielding skill number of a player as an integer"""
        return self.fielding

    def get_stamina(self):
        """Returns the stamina skill number of a player as an integer"""
        return self.stamina

    def get_rating(self):
        """Returns the total rating of a pitcher by adding all their skills divided by four"""
        return (self.velocity + self.control + self.stamina + self.fielding) / 4
    
    def get_player_stats(self):
        pass


