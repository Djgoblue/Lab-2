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
