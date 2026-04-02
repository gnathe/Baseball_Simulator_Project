from player import Player

class Pitcher(Player):
    
    def __init__(self, name, number, salary, team, velocity, control, fielding, stamina):
        super().__init__(name, number, salary, team)
        self.velocity = velocity
        self.control = control
        self.fielding = fielding
        self.stamina = stamina
    
    def get_velocity(self):
        return self.velocity

    def get_control(self):
        return self.control

    def get_fielding(self):
        return self.fielding

    def get_stamina(self):
        return self.stamina

    def get_stats(self):
        pass

pitcher = Pitcher("Rhett Moseley", 5, 3000000.00, "The Mets", 5, 5, 5, 5)
print(pitcher)