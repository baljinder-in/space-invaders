from pathlib import Path
import pygame


# baseDir = Path(__file__).resolve().parent

class Alien(pygame.sprite.Sprite):
    def __init__(self, color, x, y):
        super().__init__()
        alienImg = './imgs/' + color + '.png'
        self.image = pygame.image.load(alienImg).convert_alpha()
        self.rect = self.image.get_rect(topleft=(x,y))
        self.x = float(self.rect.x)

        if color == 'yellow':
            self.points = 150
        elif color == 'green':
            self.points = 100
        elif color == 'red':
            self.points = 50
        # total is 4k

    def update(self, direction, speed=1.0):
        self.x += direction * speed
        self.rect.x = round(self.x)