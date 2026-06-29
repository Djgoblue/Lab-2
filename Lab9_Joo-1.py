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

    #Main loop
    choice = input("\nDo you want to play? (yes/no): ")
    
    while choice == "yes":
        player1.toss_coins()
        player2.toss_coins()

        #Get coin sides
        coin1 = player1.get_coin_side()
        coin2 = player2.get_coin_side()

        print(f"\n{player1.get_name()} tossed {coin1}.")
        print(f"{player2.get_name()} tossed {coin2}.")

        #Determine winner
        if coin1 == coin2:
            print("Player 1 wins!")
            player1.win_coin()
            player2.lose_coin()
        else:
            print("Player 2 wins!")
            player2.win_coin()
            player1.lose_coin()
        
        print(f"\n{player1.get_name()} has {player1.get_wallet()} coins.")
        print(f"{player2.get_name()} has {player2.get_wallet()} coins.")

        #Replay option
        choice = input("\nDo you want to play again? (yes/no): ")

        #Score check
        print(f"Player 1: {player1.get_wallet()} coins.")
        print(f"Player 2: {player2.get_wallet()} coins.")

        if player1.get_wallet() > player2.get_wallet():
            print("Player 1 wins!")
        
        elif player1.get_wallet() < player2.get_wallet():
            print("Player 2 wins!")

        else:
            print("It's a tie!")

main()