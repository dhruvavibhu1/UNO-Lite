"""card.py"""

class Card:
    """Class to define cards"""
    def __init__(self, colour, value):
        self.colour = colour
        self.value = value

    def matches(self, other):
        # returns True if this card is played
        return(
            self.colour == other.colour or self.value == other.value
        )

    def __str__(self):
        return f"{self.colour} {self.value}"