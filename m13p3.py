
FILE_NAME = "players.txt"


def load_players(file_name):
    """Read 'name,average' lines from a file into a dictionary."""
    players = {}
    with open(file_name, "r") as file:
        for line in file:
            line = line.strip()
            if line:  # skip blank lines
                name, avg = line.split(",")
                players[name] = float(avg)
    return players


def print_players(players):
    """Print the dictionary in two columns with headers."""
    print(f"{'Player':<12}{'Average':>10}")
    print("-" * 22)
    for name, avg in players.items():
        print(f"{name:<12}{avg:>10.3f}")


player_dict = load_players(FILE_NAME)
print_players(player_dict)