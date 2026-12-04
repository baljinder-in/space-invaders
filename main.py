import sys
import pygame
from player import Player

class Game:
    # initialize the game with aliens and player
    def __init__(self):
        playerSprite = Player((screenWidth/2,screenHeight),5,screenWidth,screenHeight) # Create a player sprite at the specified position
        self.player = pygame.sprite.GroupSingle(playerSprite) # Create a sprite group for the player


    # update the state of the game, including player and alien positions
    def updateGame(self):
        self.player.update()

        self.player.sprite.lasers.draw(window)
        self.player.draw(window) # Draw the player sprite on the window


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