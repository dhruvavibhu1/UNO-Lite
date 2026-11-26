'''deck.py'''

import random
from card import Card

class Deck:
    """Class representing a pile of cards"""
    def __init__(self):
        self.cards = []
        colour = ['RED', 'YELLOW', 'GREEN', 'BLUE']
        values = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

        for colour in colours:
            for value in values:
                self.cards.append(Card(colour, value))

        """Shuffle the deck"""
        random.shuffle(self.cards)

    def draw(self):
        if not self.cards:
            return None
        return self.cards.pop()