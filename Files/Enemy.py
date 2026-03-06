from rich import emoji

class Enemy:

    tipo = ""
    icon = ""
    life = 0
    attacks = []
    damage = 0

    def __init__(self,type,icon,life):
        self.type = type
        self.icon = icon
        self.life = life

    def attack():
        pass