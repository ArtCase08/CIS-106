# Soccer Team Roster Manager
# What this program does:
# This program helps a soccer coach keep track of the players on a team.
# When it starts, it loads any players that were saved last time from
# roster.txt. Then a menu shows up and the user types a number to pick
# what to do: add a player, remove a player, view the roster, look up a
# player by jersey number, see team stats (total goals, top scorer, etc.),
# or save a team report to a text file. When the user exits, the roster
# is saved so it's still there next time the program runs.
# How it's built:
# A Player class holds each player's name, position, jersey number and goals.
# All the Player objects are kept in one list called roster.
# main() is where the program starts. It loads the roster, then keeps
# showing the menu in a loop until the user picks Exit.
# Every menu option has its own function.

DATA_FILE = "roster.txt"          # stores the players between runs
REPORT_FILE = "team_report.txt"   # the report the user can print or turn in
POSITIONS = ["GK", "DEF", "MID", "FWD"]

# A Player has a name, position, jersey number and goals scored
class Player:
    def __init__(self, name, position, number, goals):
        self.name = name
        self.position = position
        self.number = number
        self.goals = goals
    # returns the player as one line for the data file (name,position,number,goals)
    def to_file_line(self):
        return f"{self.name},{self.position},{self.number},{self.goals}\n"
    # returns the player as one lined-up row for the roster table
    def to_table_row(self):
        return f"{self.number:<5}{self.name:<22}{self.position:<6}{self.goals:>5}\n"

# Reads the players saved last time from the data file into the roster list.
# If the file doesn't exist yet, the roster just starts empty.
def load_roster(filename, roster):
    try:
        infile = open(filename, "r")
        for line in infile:
            line = line.strip()
            if line != "":
                parts = line.split(",")
                player = Player(parts[0], parts[1], int(parts[2]), int(parts[3]))
                roster.append(player)
        infile.close()
        print(len(roster), "player(s) loaded from", filename)
    except FileNotFoundError:
        print("No saved roster found, starting a new team.")

# Writes every player in the roster to the data file so they load next time
def save_roster(filename, roster):
    outfile = open(filename, "w")
    for player in roster:
        outfile.write(player.to_file_line())
    outfile.close()

# Prints the menu and returns the option the user typed
def menu():
    print()
    print("===== Soccer Team Roster =====")
    print("1) Add Player")
    print("2) Remove Player")
    print("3) View Roster")
    print("4) Look Up Player by Jersey #")
    print("5) Team Stats")
    print("6) Save Team Report to File")
    print("7) Exit")
    choice = input("Pick an option (1-7): ")
    return choice.strip()

# Keeps asking until the user enters a whole number, then returns it
def ask_whole_number(prompt):
    answer = input(prompt).strip()
    while not answer.isdigit():
        print("That's not a valid number, try again.")
        answer = input(prompt).strip()
    return int(answer)

# Looks through the roster for a jersey number.
def find_player(roster, number):
    for i in range(len(roster)):
        if roster[i].number == number:
            return i
    return -1

# Gets a new player's info from the user and adds them to the roster
def add_player(roster):
    print()
    print("-- Add Player --")
    name = input("Player name: ").strip()
    while name == "":
        name = input("Name can't be empty. Player name: ").strip()
    
    # position has to be one of the four choices
    position = input("Position (GK, DEF, MID, FWD): ").strip().upper()
    while position not in POSITIONS:
        position = input("Pick GK, DEF, MID, or FWD: ").strip().upper()

    # two players can't wear the same number
    number = ask_whole_number("Jersey number: ")
    while find_player(roster, number) != -1:
        print("Number", number, "is already taken.")
        number = ask_whole_number("Jersey number: ")
    goals = ask_whole_number("Goals this season: ")
    roster.append(Player(name, position, number, goals))
    print(f"{name} (#{number}) added to the team.")

# Takes a player off the roster using their jersey number
def remove_player(roster):
    print()
    print("-- Remove Player --")
    if len(roster) == 0:
        print("The roster is empty.")
    else:
        number = ask_whole_number("Jersey number of player to remove: ")
        spot = find_player(roster, number)
        if spot == -1:
            print(f"No player is wearing #{number}.")
        else:
            confirm = input(f"Remove {roster[spot].name}? (y/n): ").strip().lower()
            if confirm == "y":
                removed = roster.pop(spot)
                print(removed.name, "was removed.")
            else:
                print("Nothing was removed.")

# Builds the roster table as one string so it can go on the screen or in a file
def roster_table(roster):
    table = f"{'#':<5}{'Name':<22}{'Pos':<6}{'Goals':>5}\n"
    table += "-" * 38 + "\n"
    for player in roster:
        table += player.to_table_row()
    return table

# Shows every player on the team
def view_roster(roster):
    print()
    print("-- Team Roster --")
    if len(roster) == 0:
        print("No players yet. Add some with option 1.")
    else:
        print(roster_table(roster))

# Finds one player by jersey number and shows their info
def look_up_player(roster):
    print()
    print("-- Look Up Player --")
    number = ask_whole_number("Jersey number: ")
    spot = find_player(roster, number)
    if spot == -1:
        print(f"Nobody on the team wears #{number}.")
    else:
        p = roster[spot]
        print(f"#{p.number} {p.name} - {p.position} - {p.goals} goals")

# Works out total goals, average goals, the top scorer and how many
# players are at each position. Returns it all as one string.
def team_stats(roster):
    if len(roster) == 0:
        return "No players yet, so no stats.\n"
    total_goals = 0
    top_scorer = roster[0]
    for player in roster:
        total_goals += player.goals
        if player.goals > top_scorer.goals:
            top_scorer = player
    average = total_goals / len(roster)
    stats = f"Players on team: {len(roster)}\n"
    stats += f"Total goals: {total_goals}\n"
    stats += f"Average goals per player: {average:.1f}\n"
    stats += f"Top scorer: {top_scorer.name} ({top_scorer.goals} goals)\n"

    # count how many players are at each position
    for pos in POSITIONS:
        count = 0
        for player in roster:
            if player.position == pos:
                count += 1
        stats += f"{pos}: {count}\n"
    return stats

# Writes the roster table and team stats to the report file
def save_report(roster):
    outfile = open(REPORT_FILE, "w")
    outfile.write("SOCCER TEAM REPORT\n\n")
    if len(roster) > 0:
        outfile.write(roster_table(roster))
        outfile.write("\n")
    outfile.write("TEAM STATS\n")
    outfile.write(team_stats(roster))
    outfile.close()
    print("Team report saved to", REPORT_FILE)

# Starts the program: loads the saved roster, then runs the menu until the user exits
def main():
    roster = []
    load_roster(DATA_FILE, roster)
    choice = ""
    while choice != "7":
        choice = menu()
        if choice == "1":
            add_player(roster)
        elif choice == "2":
            remove_player(roster)
        elif choice == "3":
            view_roster(roster)
        elif choice == "4":
            look_up_player(roster)
        elif choice == "5":
            print()
            print("-- Team Stats --")
            print(team_stats(roster))
        elif choice == "6":
            save_report(roster)
        elif choice == "7":
            save_roster(DATA_FILE, roster)
            print("Roster saved. See you at practice!")
        else:
            print("Please pick a number from 1 to 7.")

main()