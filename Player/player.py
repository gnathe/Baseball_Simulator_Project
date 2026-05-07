from abc import ABC, abstractmethod

class Player(ABC):
    
    def __init__(self, name, team, number, salary):
        """
        Instantiates a Player object with a name, number, salary, and team

        Parameters:
            name: (String) the name of the player
            number: (int) the number the player wears
            salary: (float) the player's salary if on a team, or their requested salary if they are a free agent
            team: (String) the name of the player's team, or "Free Agent" if team is None
        """
        self.name = name
        self.team = team if team else "Free Agent"
        self.number = int(number[1:])
        self.salary = float(salary[1:])
        
    def get_name(self):
        """Returns the name of the player as a String"""
        return self.name

    def get_number(self):
        """Returns the number the player wears as an int"""
        return self.number

    def get_salary(self):
        """Returns the salary/requested salary of the player as a float"""
        return self.salary

    def get_team(self):
        """Returns the team of the player, or "Free Agent" if not on a team, as a String"""
        return self.team
    
    def is_star(self):
        return self.get_rating() >= 85
    
    def is_overpaid(self):
        return self.salary >= 850000 and self.get_rating() < 70
    
    def is_underpaid(self):
        return self.salary <= 700000 and self.get_rating() >= 80

    def __str__(self):
        """Returns a string implementation of a player object"""
        return f"#{self.number} {self.name} | Overall Rating: {self.get_rating()} | Salary: ${self.salary:.2f}"

    @abstractmethod
    def get_rating(self):
        pass

    @abstractmethod
    def get_player_stats(self):
        pass



    


