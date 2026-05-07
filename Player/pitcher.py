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
        velocity = int(velocity)
        control = int(control)
        stamina = int(stamina)
        fielding = int(fielding)

        if velocity <= 0 or control <= 0 or stamina <= 0 or fielding <= 0:
            raise ValueError("Skill scores must be greater than zero.")

        super().__init__(name, team, number, salary)

        self.velocity = velocity
        self.control = control
        self.stamina = stamina
        self.fielding = fielding
    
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
        print(f"Name: {self.name}")
        print(f"Team: {self.team}")
        print(f"Number: #{self.number}\n")
        print(f"Velocity Rating: {self.velocity}")
        print(f"Control Rating: {self.control}")
        print(f"Stamina Rating: {self.stamina}")
        print(f"Fielding Rating: {self.fielding}\n")
        print(f"Overall Rating: {self.get_rating()}")
        print(f"Star Player: {self.is_star()}")
        print(f"Overpaid: {self.is_overpaid()}")
        print(f"Underpaid: {self.is_underpaid()}")


