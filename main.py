import sys
import pygame
from player import Player
from alien import Alien
import barrier

class Game:
    # initialize the game with aliens and player
    def __init__(self):
        playerSprite = Player((screenWidth/2,screenHeight),5,screenWidth,screenHeight) # Create a player sprite at the specified position
        self.player = pygame.sprite.GroupSingle(playerSprite) # Create a sprite group for the player

        #aliens
        self.aliens = pygame.sprite.Group()
        self.spawnAliens(rows=6,cols=8)
        self.alienDirection = 1 # initial alien direction to +ve x-axis

        #barriers
        self.barrierSprite = barrier.barrierSprite
        self.blockSize = 6
        self.blocks = pygame.sprite.Group()
        # barrier position on x-axis, barrier position on y-axis, else is distance from left
        self.spawnBarriers(0, 450, 70, 200, 330,460)

    def spawnBarrier(self, xStartPosition, yStartPosition, xOffset):
        for rowIndex, row in enumerate(self.barrierSprite):
            for colIndex, col in enumerate(row):
                if col == 'x':
                    x = xStartPosition + colIndex * self.blockSize +xOffset
                    y = yStartPosition + rowIndex * self.blockSize
                    block = barrier.Barrier(self.blockSize,x,y)
                    self.blocks.add(block)

    def spawnBarriers(self,xStartPosition, yStartPosition, *offset):
        for xOffset in offset:
            self.spawnBarrier(xStartPosition, yStartPosition, xOffset)
                    


    def spawnAliens(self,rows,cols):
        for rowIndex, row in enumerate(range(rows)):
            for colIndex, col in enumerate(range(cols)):
                # colIndex * (distance between aliens) + (starting x position)
                x = colIndex * 60 + 70
                y = rowIndex * 48 + 10
                
                if rowIndex == 0: alienSprite = Alien('yellow',x,y)
                elif rowIndex >=1 and rowIndex <3: alienSprite = Alien('green',x,y)
                elif rowIndex >=3 and rowIndex <6: alienSprite = Alien('red',x,y)
                self.aliens.add(alienSprite) # Add the alien sprite to the aliens group

    def aliensBoundaryCheck(self):
        spawnedAliens = self.aliens.sprites()
        for alien in spawnedAliens:
            if alien.rect.right >=screenWidth:
                self.alienDirection = -1
                if self.aliens:
                    for alien in self.aliens.sprites():
                        alien.rect.y += 2 # Move the aliens down by 2 pixels
            elif alien.rect.left <= 0:
                self.alienDirection = 1
                if self.aliens:
                    for alien in self.aliens.sprites():
                        alien.rect.y += 2 # Move the aliens down by 2 pixels

    # update the state of the game, including player and alien positions
    def updateGame(self):
        self.player.update()
        self.aliens.update(self.alienDirection) # Update the alien positions with a specified direction
        self.aliensBoundaryCheck() # Check if any aliens have reached the boundary of the screen

        self.player.sprite.lasers.draw(window)
        self.player.draw(window) # Draw the player sprite on the window
        self.aliens.draw(window) # Draw the alien sprites on the window
        self.blocks.draw(window) # Draw the barrier blocks on the window


pygame.init()
screenWidth = 600
screenHeight = 600
window = pygame.display.set_mode((screenWidth, screenHeight))
frames = pygame.time.Clock() #for frame rates of game
game = Game()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    window.fill((90, 50, 30))
    game.updateGame() # Update the game state

    pygame.display.flip()
    frames.tick(60)