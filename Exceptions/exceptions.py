class TeamNotFoundError(Exception):
    '''
    Defining a custom error class for when a team cannot be found, thus breaking a method's execution
    '''
    pass

class PlayerNotFoundError(Exception):
    '''
    Defining a custom error class for when a player cannot be found, thus breaking a method's execution
    '''
    pass

class InvalidGameError(Exception):
    '''
    Defining a custom error class for when an invalid game simulation is attempted (Same team, not enough teams, etc)
    '''
    pass