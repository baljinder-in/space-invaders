import sys
import pygame

class Game:
    # initialize the game with aliens and player
    def initiateGame(self):
        pass
    # update the state of the game, including player and alien positions
    def updateGame(self):
        pass


pygame.init()
screenWidth = 600
screenHeight = 600
window = pygame.display.set_mode((screenWidth, screenHeight))
frames = pygame.time.Clock() #for frame rates of game

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    window.fill((0, 0, 0))
    pygame.display.flip()
    frames.tick(60)