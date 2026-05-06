from League.league import League

def main():
    league = League()

    # Load teams first
    league.load_team("data/modified_players.csv", "The Sandhampton Sabercats")
    league.load_team("data/modified_players.csv", "The Elham Elks")
    league.load_team("data/modified_players.csv", "The Great Melford Mammoths")
    league.load_team("data/modified_players.csv", "The Greencester Grizzlies")
    league.load_team("data/modified_players.csv", "The Moonwood Monarchs")
    league.load_team("data/modified_players.csv", "The Frostport Freeze")
    league.load_team("data/modified_players.csv", "The Dodgefield Dukes")
    league.load_team("data/modified_players.csv", "The Lake Valley Loons")
    league.load_team("data/modified_players.csv", "The Bellby Bull Riders")
    league.load_team("data/modified_players.csv", "The North Goldley Norsemen")
    league.load_team("data/modified_players.csv", "The Queensmouth Quakes")
    league.load_team("data/modified_players.csv", "The Riverworth Raindogs")
    league.load_team("data/modified_players.csv", "The Westness City Wolves")
    league.load_team("data/modified_players.csv", "The Sageside Sentinels")
    league.load_team("data/modified_players.csv", "The Shadow Creek Shamrocks")
    league.load_team("data/modified_players.csv", "The Valen Island Villains")

    running = True

    while running:
        print("\nBASEBALL SIMULATOR")
        print("1. View teams")
        print("2. Simulate one game")
        print("3. Simulate season")
        print("4. View standings")
        print("5. View roster")
        print("6. Drop player")
        print("7. Trade players")
        print("8. Quit")   

        choice = input("Choose an option: ")

        if choice == "1":
            print()
            place = 1
            for team_name in league.teams:
                print(f"{place}. team_name")

        elif choice == "2":
            team1 = input("Enter first team name: ")
            team2 = input("Enter second team name: ")

            if team1 in league.teams and team2 in league.teams:
                league.simulate_game(team1, team2)
            else:
                print("One or both teams were not found.")

        elif choice == "3":
            league.simulate_season()
            print("Season simulated.")

        elif choice == "4":
            league.print_standings()

        elif choice == "5":
            team_name = input("Enter team name: ")
            league.print_roster(team_name)

        elif choice == "6":
            team_name = input("Enter team name: ")
            player_name = input("Enter player name to drop: ")
            league.drop_player(team_name, player_name)

        elif choice == "7":
            team1 = input("Enter first team name: ")
            player1 = input("Enter player from first team: ")

            team2 = input("Enter second team name: ")
            player2 = input("Enter player from second team: ")

            league.trade_players(team1, player1, team2, player2)
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()





























































def main():
    print("Baseball Simulator")

if __name__ == "__main__":
    main()