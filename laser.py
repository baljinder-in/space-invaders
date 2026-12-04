import pygame

class Laser(pygame.sprite.Sprite):
    def __init__(self, position, speed, screenHeight):
        super().__init__()
        self.image = pygame.Surface((4, 15))
        self.image.fill((255, 255, 255))
        self.rect = self.image.get_rect(center=position)
        self.speed = speed
        self.screenHeight = screenHeight

    def destroyLaser(self):
        if self.rect.y <= -50 or self.rect.y >= self.screenHeight + 50:
            self.kill()

    def update(self):
        self.rect.y += self.speed
        self.destroyLaser()
      