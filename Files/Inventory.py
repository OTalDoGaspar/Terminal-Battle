import json

class Inventory:

    items = []
    space = 0
    playerStats = None

    def __init__(self,player):
        self.items.append("Bare hands")
        self.space = 5
        self.playerStats = player

    @property
    def items(self):
        return self.items

    @property
    def space(self):
        return self.space
    @space.setter
    def space(self, space):
        self.space = space

    def AddToInv(item):
        pass

    def RemoveFromInv(item):
        pass