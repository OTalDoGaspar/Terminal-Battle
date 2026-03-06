class Player:
    xp = 0
    level = 0
    name = ""
    life = 0
    items = ""
    actualItem = ""
    habilities = ""

    def __init__(self, name, inventory):
        self.name = name
        self.items = inventory
        self.habilities = self.habilities
        self.level = 1
        self.life = 10
        self.xp = 0
    @property
    def name(self):
        return self.name
    @name.setter
    def name(self, name):
        self.name = name

    @property
    def life (self):
        return self.life
    @life.setter
    def life(self, life):
        self.life - life

    @property
    def actualItem(self):
        return self.actualItem
    @actualItem.setter
    def actualItem(self, item):
        self.actualItem = item

    def attack(self, target, weapon):
        pass