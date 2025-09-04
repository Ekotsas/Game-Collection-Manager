import json

try:
    with open("games.json", "r") as f:
        games = json.load(f)
except FileNotFoundError:
    games = []

while True:
    print("\n--- Game Collection Manager ---")
    print("1. Add a game")
    print("2. View games")
    print("3. Remove a game")
    print("4. Total games + average hours")
    print("5. Search games")
    print("6. Update hours")
    print("7. Sort by hours")
    print("8. Exit")

    choice = input("Enter your choice (1-6): ")
    if choice == "1":
        title = input("Enter game title:")
        hours_played_input = input("Enter hours played: ")

        if hours_played_input.replace(".", "", 1).isdigit():
            hours_played = float(hours_played_input)
            if hours_played >= 0:
                games.append({"title": title, "hours_played": hours_played})
                print(f"{title} added with {hours_played} hours! ")

                with open("games.json", "w") as f:
                    json.dump(games, f, indent=4)
            else:
                print("Hours must be 0 or more")
        else:
            print("Invalid number")
    elif choice == "2":
        if not games:
            print("No games found ")
        else:
            print("Your games: ")
            for number, game in enumerate(games, start = 1):
                print(f"{number}. {game['title']} - {game['hours_played']: .1f} hours")
    elif choice == "3":
        if not games:
            print("No games found to remove!")
        else:
            print("Your games: ")
            for number, game in enumerate(games, start = 1):
                print(f"{number}. {game['title']} - {game['hours_played']: .1f} hours")
            remove_index = int(input("Enter index to remove a game:"))
            if 1 <= remove_index <= len(games):
                removed_game = games.pop(remove_index - 1)
                print(f"{removed_game['title']} has been removed from your list")
                with open("games.json", "w") as f:
                    json.dump(games, f, indent = 4)
            else:
                print("Invalid index")
    elif choice == "4":
        if not games:
            print("No games found in your collection! ")
        else:
            total_games = len(games)
            avg_hours_played = sum(game['hours_played'] for game in games) / total_games
            print(f"You have {total_games} game(s) with an average of {avg_hours_played:.2f} hours played.")
    elif choice == "5":
        keyword = input("Enter keyword to search: ").lower()
        found = []

        for game in games:
            if keyword in game['title'].lower():
                found.append(game)
            if found:
                print("Games found")
                for number, game in enumerate(found, start = 1):
                    print(f"{number}. {game['title']} - {game['hours_played']: .1f} hours")
            else:
                print("No games matched your search")
    elif choice == "6":
        if not games:
            print("No games to update!")
        else:
            print("Your games:")
            for number, game in enumerate(games, start = 1):
                print(f"{number}. {game['title']} - {game['hours_played']: .1f} hours")
            update_index = int(input("Enter index to update a game:"))
            if 1 <= update_index <= len(games):
                new_hours_input = input("Enter new hours played: ")
                if new_hours_input.replace(".", "", 1).isdigit():
                    new_hours_played = float(new_hours_input)
                    if new_hours_played >= 0:
                        # Update the hours
                        games[update_index - 1]["hours_played"] = new_hours_played
                        print(f"{games[update_index - 1]['title']} updated to {new_hours_played:.1f} hours!")
                        # Save to JSON
                        with open("games.json", "w") as f:
                            json.dump(games, f, indent = 4)
                    else:
                        print("Hours must be 0 or more")
                else:
                    print("Invalid number")
            else:
                print("Invalid game number")
    elif choice == "7":
        if not games:
            print("No games to sort!")
        else:
            print("Sort by hours:")
            print("1. Ascending (lowest → highest)")
            print("2. Descending (highest → lowest)")
            sort_choice = input("Enter your choice (1 or 2): ")

            if sort_choice == "1":
                sorted_games = sorted(games, key=lambda g: g['hours_played'])
            elif sort_choice == "2":
                sorted_games = sorted(games, key=lambda g: g['hours_played'], reverse=True)
            else:
                print("Invalid choice")
                sorted_games = []

            if sorted_games:
                print("\nSorted Games:")
                for number, game in enumerate(sorted_games, start=1):
                    print(f"{number}. {game['title']} - {game['hours_played']:.1f} hours")
    elif choice == "8":
        print("Exiting Game Collection Manager. Goodbye!")
        break