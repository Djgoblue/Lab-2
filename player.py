"""
Player Class
Daniel Joo
Creates a player with a name, wallet of coins, and a coin to toss.
6/28/26
"""

from coin import Coin

#Set up player class
class Player:
    def __init__(self, name):
        self.__name = name
        self.__wallet = 20
        self.__coin = Coin()
    
    #Toss coin
    def toss_coins(self):
        self.__coin.toss()
    
    #Get coin side
    def get_coin_side(self):
        return self.__coin.get_sideup()
    
    #Adds coins to wallet
    def win_coin(self):
        self.__wallet += 1

    #Subtracts coins from wallet
    def lose_coin(self):
        self.__wallet -= 1
    
    #Returns value of wallet
    def get_wallet(self):
        return self.__wallet
    
    #Returns name of player
    def get_name(self):
        return self.__name