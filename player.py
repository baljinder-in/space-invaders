from pathlib import Path
import pygame
from laser import Laser

baseDir = Path(__file__).resolve().parent
playerImg = baseDir / "imgs" / "player.png"

class Player(pygame.sprite.Sprite):
    def __init__(self,position, speed, screenWidth, screenHeight):
        super().__init__()

        self.image = pygame.image.load(playerImg).convert_alpha()  # Load the player image
        self.rect = self.image.get_rect(midbottom=position)  # Get the rectangle of the image for positioning
        self.speed = speed
        self.screenWidth = screenWidth
        self.screenHeight = screenHeight
        self.ready = True
        self.laserTime = 0
        self.laserTimeout = 500 # ms

        self.lasers = pygame.sprite.Group()

    def playerInput(self):
        # Get the state of all keyboard buttons
        keys = pygame.key.get_pressed()  

        if keys[pygame.K_RIGHT]: 
            self.rect.x += self.speed
        elif keys[pygame.K_LEFT]:
            self.rect.x -= self.speed

        if keys[pygame.K_SPACE] and self.ready:
            self.fireLaser()
            self.ready = False
            self.lastFire = pygame.time.get_ticks()  # tiem when last laser fired

    def reloadLaser(self):
        if not self.ready:
            currentTime = pygame.time.get_ticks()
            if currentTime - self.lastFire >= self.laserTimeout:
                self.ready = True


    def playerBoundaryDetection(self):
        if self.rect.left <= 0:
            self.rect.left = 0
        elif self.rect.right >= self.screenWidth:
            self.rect.right = self.screenWidth 

    def fireLaser(self):
        self.lasers.add(Laser(self.rect.center, -8, self.screenHeight)) 


    def update(self):
        self.playerInput()  # Update the player's position based on input
        self.playerBoundaryDetection()
        self.reloadLaser()
        self.lasers.update()