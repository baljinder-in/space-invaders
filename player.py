from pathlib import Path
import pygame

baseDir = Path(__file__).resolve().parent
playerImg = baseDir / "imgs" / "player.png"

class Player(pygame.sprite.Sprite):
    def __init__(self,position):
        super().__init__()
        self.image = pygame.image.load(playerImg).convert_alpha()  # Load the player image
        self.rect = self.image.get_rect(midbottom=position)  # Get the rectangle of the image for positioning