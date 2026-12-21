BASEBALL LEAGUE SIMULATOR
CSCI 160 Final Project

Authors:
- Gabe Nathe
- Erick Montalvo

Date:
May 7, 2026

--------------------------------------------------
PROJECT OVERVIEW
--------------------------------------------------

The Baseball League Simulator is an object-oriented baseball
management and simulation program written in Python.

The project allows users to:
- Load baseball teams and players from a CSV file
- View team rosters
- Search for players
- Simulate games
- Simulate full seasons
- View league standings
- Trade and drop players
- View overpaid and underpaid players
- View league star players

--------------------------------------------------
PROJECT STRUCTURE
--------------------------------------------------

Main.py
    Main menu-driven interface

League/
    league.py
    team.py

Player/
    player.py

    Pitchers/
        pitcher.py
        starting_pitcher.py
        relief_pitcher.py

    PositionPlayer/
        position_player.py

        Infielders/
            catcher.py
            first_baseman.py
            second_baseman.py
            shortstop.py
            third_baseman.py

        Outfielders/
            left_fielder.py
            center_fielder.py
            right_fielder.py

Exceptions/
    exceptions.py

Tests/
    tests_league.py
    tests_team.py
    tests_player.py

Data/
    modified_players.csv

--------------------------------------------------
REQUIREMENTS
--------------------------------------------------

Python Version:
- Python 3.10 or newer recommended

Required Modules:
- random
- argparse
- unittest

--------------------------------------------------
HOW TO RUN THE PROGRAM
--------------------------------------------------

Run the program from the project root directory:

python main.py Data/modified_players.csv

--------------------------------------------------
COMMAND LINE ARGUMENTS
--------------------------------------------------

Optional Arguments:

--simulate-season
    Automatically simulates a season on startup

--print-standings
    Prints standings after startup

Example:

python main.py Data/modified_players.csv --simulate-season --print-standings

--------------------------------------------------
HOW TO RUN TESTS
--------------------------------------------------

Run all tests:

python -m unittest

OR run a specific test file:

python -m unittest Tests.tests_league

--------------------------------------------------
FEATURES
--------------------------------------------------
Once running, the program will provide the following menu:

1. View all teams
2. View team roster
3. View player stats
4. Search player
5. View team summary
6. View league stars
7. View overpaid players
8. View underpaid players
9. Trade players
10. Drop player
11. Simulate one game
12. Simulate season
13. View standings
14. Quit
Choose an option: 

Enter the number 1-14 to execute the desired functionality. 
Option 14 ends the program, otherwise the menu will loop.
