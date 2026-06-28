"""
Game data
Daniel Joo
Runs the game and contains the main loop and rules
6/28/26
"""

from player import Player

def main():
    print("Coin Match Game")
    #Set up players
    player1 = Player('Player 1')
    player2 = Player('Player 2')
    print(f"{player1.get_name()} has {player1.get_wallet()} coins.")
    print(f"{player2.get_name()} has {player2.get_wallet()} coins.")

