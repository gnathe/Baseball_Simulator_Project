from League.league import League
from Exceptions.exceptions import TeamNotFoundError
from Exceptions.exceptions import PlayerNotFoundError
from Exceptions.exceptions import InvalidGameError
import argparse

def main():
        # Load teams
    def load_all_teams(league, filename):

        team_names = [
            "Sandhampton Sabercats",
            "Elham Elks",
            "Great Melford Mammoths",
            "Greencester Grizzlies",
            "Moonwood Monarchs",
            "Frostport Freeze",
            "Dodgefield Dukes",
            "Lake Valley Loons",
            "Bellby Bull Riders",
            "North Goldley Norsemen",
            "Queensmouth Quakes",
            "Riverworth Raindogs",
            "Westness City Wolves",
            "Sageside Sentinels",
            "Shadow Creek Shamrocks",
            "Valen Island Villains"
        ]

        for team_name in team_names:
            league.load_team(filename, team_name)

    parser = argparse.ArgumentParser(description="Baseball League Simulator")
    
    parser.add_argument("filename", help="CSV file containing player data")
    parser.add_argument("--simulate-season", action="store_true", help="Automatically simulate the season on startup")
    parser.add_argument("--print-standings",action="store_true", help="Print standings on startup")

    args = parser.parse_args()

    league = League()

    load_all_teams(league, args.filename)

    if args.simulate_season:
        league.simulate_season()
    
    if args.print_standings:
        league.print_standings()

    running = True

    while running:
        try:
            print("\nBASEBALL SIMULATOR")
            print("1. View all teams")
            print("2. View team roster")
            print("3. View player stats")
            print("4. Search player")
            print("5. View team summary")
            print("6. View league stars")
            print("7. View overpaid players")
            print("8. View underpaid players")
            print("9. Trade players")
            print("10. Drop player")
            print("11. Simulate one game")
            print("12. Simulate season")
            print("13. View standings")
            print("14. Quit")

            choice = input("Choose an option: ")

            if choice == "1":
                print()
                place = 1
                for team_name in league.teams:
                    print(f"{place}. {team_name}")
                    place += 1

            elif choice == "2":
                team_name = input("Enter team name: ")
                league.print_roster(team_name)

            elif choice == "3":
                player_name = input("Enter player name: ")

                found = False

                for team in league.teams.values():

                    for position in team.players:

                        for player in team.players[position]:

                            if player.name.lower() == player_name.lower():

                                print(player.get_player_stats())
                                found = True
                                break

                if not found:
                    print("Player not found.")

            elif choice == "4":
                player_name = input("Enter player name: ")
                league.search_player(player_name)

            elif choice == "5":
                team_name = input("Enter team name: ")
                league.teams[team_name].print_team_summary()

            elif choice == "6":
                all_stars = league.get_all_stars()

                if len(all_stars) == 0:
                    print("No star players found.")
                else:
                    print("\nLEAGUE STAR PLAYERS")
                rank = 1
                for player in all_stars:
                    print(f"{rank}. {player}")
                    rank += 1

            elif choice == "7":
                overpaid = league.get_overpaid_players()
                if len(overpaid) == 0:
                    print("No overpaid players found.")
                else:
                    print("\nLEAGUE OVERPAID PLAYERS")
                for player in overpaid:
                    print(player)

            elif choice == "8":
                underpaid = league.get_underpaid_players()
                if len(underpaid) == 0:
                    print("No underpaid players found.")
                else:
                    print("\nLEAGUE UNDERPAID PLAYERS")
                for player in underpaid:
                    print(player)

            elif choice == "9":
                team1 = input("Enter first team: ")
                player1 = input("Enter player from first team: ")
                team2 = input("Enter second team: ")
                player2 = input("Enter player from second team: ")
                league.trade_players(team1, player1, team2, player2)

            elif choice == "10":
                team_name = input("Enter team name: ")
                player_name = input("Enter player to drop: ")
                league.drop_player(team_name, player_name)

            elif choice == "11":
                team1 = input("Enter first team: ")
                team2 = input("Enter second team: ")
                league.simulate_game(team1, team2)

            elif choice == "12":
                league.simulate_season()
                print("Season simulated.")

            elif choice == "13":
                league.print_standings()

            elif choice == "14":
                running = False
                print("Goodbye!")

            else:
                print("Invalid option.")

        except TeamNotFoundError as e:
            print(e)

        except PlayerNotFoundError as e:
            print(e)

        except InvalidGameError as e:
            print(e)

if __name__ == "__main__":
    main()