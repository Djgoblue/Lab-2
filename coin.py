"""
Coin class
Daniel Joo
Creates a single tossable coin with a heads or tails value
6/28/26
"""

import random as r

#Set up coin class
class Coin:
    def __init__(self):
        self.__sideup = 'Heads'
    
    #Define toss method  
    def toss(self):
        if r.randint(0, 1) == 0:
            self.__sideup = 'Heads'
        else:
            self.__sideup = 'Tails'
    
    #Returns result of toss
    def get_sideup(self):
        return self.__sideup