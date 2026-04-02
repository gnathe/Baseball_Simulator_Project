from abc import ABC, abstractmethod

class Player(ABC):
    
    def __init__(self, name, number, salary, team):
        self.name = name
        self.number = int(number)
        self.salary = float(salary)
        self.team = team if team else "Free Agent"

    def get_name(self):
        return self.name

    def get_number(self):
        return self.number

    def get_salary(self):
        return self.salary

    def get_team(self):
        return self.team

    def __str__(self):
        if team:
            return f"{self.name} wears number {self.number} and plays for the {self.team}, and has a salary of {self.salary}."

        return f"{self.name} wears number {self.number}, is a free agent, and has a requested salary of {self.salary}."

    @abstractmethod
    def get_stats(self):
        pass
