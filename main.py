# Assignment 1 - Inputs & Variables: Create a program that accepts the following inputs:
# Player name, Passing yards, Passing touchdowns, Interceptions, Rushing yards, and Rushing touchdowns. 
# The program should calculate and display the player's fantasy football points.

player_name = input("What is the players name? ")
player_pass_yards = input("How many passing yards did the player have? ")
player_pass_tds = input("How many passing tds did the player have? ")
player_ints = input("How many ints did the player throw? ")
player_rush_yards = input("How many rush yards did the player have? ")
player_rush_tds = input("How many rushing tds did the player have? ")

pass_yards = int(player_pass_yards) / 25
pass_tds = int(player_pass_tds) * 4
ints_thrown = int(player_ints) * -2
rush_yards = int(player_rush_yards) / 10
rush_tds = int(player_rush_tds) * 6

total_points = pass_tds + ints_thrown + rush_tds + pass_yards + rush_yards

print(f"""
    --- PLAYER STAT REPORT ---
        Player Name: {player_name} 
        Passing Yards: {player_pass_yards}
        Passing TD'S: {player_pass_tds}
        Interceptions: {player_ints}
        Rushing Yards: {player_rush_yards}
        Rushing TDs: {player_rush_tds} 
        Total Fantasy Points: {total_points:.2f}""")

# Assignment 2 - Functions and Modular Programming: 
# Restructure your existing fantasy football calculator into smaller, reusable functions instead of having all your code execute sequentially in one place.