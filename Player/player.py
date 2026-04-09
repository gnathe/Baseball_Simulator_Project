from abc import ABC, abstractmethod

class Player(ABC):
    
    def __init__(self, name, number, salary, team):
        """
        Instantiates a Player object with a name, number, salary, and team

        Parameters:
            name: (String) the name of the player
            number: (int) the number the player wears
            salary: (float) the player's salary if on a team, or their requested salary if they are a free agent
            team: (String) the name of the player's team, or "Free Agent" if team is None
        """
        self.name = name
        self.number = int(number)
        self.salary = float(salary)
        self.team = team if team else "Free Agent"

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

    def __str__(self):
        """Returns a string implementation of a player object"""
        if self.team:
            return f"{self.name} wears number {self.number} and plays for the {self.team}, and has a salary of ${self.salary:.2f}."

        return f"{self.name} wears number {self.number}, is a free agent, and has a requested salary of ${self.salary:.2f}."

    @abstractmethod
    def get_stats(self):
        """Not implemented yet"""
        pass


