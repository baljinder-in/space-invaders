from secrets import choice
import sys
import pygame
from laser import Laser
from player import Player
from alien import Alien
import barrier

class Game:
    # initialize the game with aliens and player
    def __init__(self):
        playerSprite = Player((screenWidth/2,screenHeight),5,screenWidth,screenHeight) # Create a player sprite at the specified position
        self.player = pygame.sprite.GroupSingle(playerSprite) # Create a sprite group for the player

        # scores/stats
        self.score = 0
        self.lives = 3
        self.hearts = pygame.image.load('./imgs/heart.png').convert_alpha()
        self.font = pygame.font.Font('./font/Jersey10-Regular.ttf', 20)


        #aliens
        self.aliens = pygame.sprite.Group()
        self.alienLasers = pygame.sprite.Group() # lasers group other than player lasers group, to distinguish between player and alien lasers
        self.spawnAliens(rows=6,cols=8)
        self.alienDirection = 1 # initial alien direction to +ve x-axis
        self.alienSpeed = 1.0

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
                self.alienDirection = -1 # on collision to right, reverse direction to left
                if self.aliens:
                    for alien in self.aliens.sprites():
                        alien.rect.y += 2 # Move the aliens down by 2 pixels
            elif alien.rect.left <= 0:
                self.alienDirection = 1 # on collision to left, reverse direction to right
                if self.aliens:
                    for alien in self.aliens.sprites():
                        alien.rect.y += 2 # Move the aliens down by 2 pixels

    def aliensFiring(self):
        if self.aliens:
            randomAlien = choice(self.aliens.sprites())
            alienLaser = Laser(randomAlien.rect.center, 6, screenHeight)
            self.alienLasers.add(alienLaser) # Add the alien laser to the alienLasers group


    def collisionChecks(self):
            #player lasers against aliens & barrier blocks
            if self.player.sprite.lasers:
                # player lasers collide with barrier blocks
                for laser in self.player.sprite.lasers:
                    if pygame.sprite.spritecollide(laser, self.blocks, True): # on collision with the barrier block, that block removes
                        laser.kill()

                # player lasers collide with aliens
                # for laser in self.player.sprite.lasers:
                    deadAliens = pygame.sprite.spritecollide(laser, self.aliens, True)
                    if deadAliens:
                        for alien in deadAliens:
                            self.score += alien.points # Increase the score by the points of the dead alien
                            self.alienSpeed += 0.07
                            laser.kill() # Remove the laser that hit the alien

            # alien lasers against player & barrier blocks
            if self.alienLasers:
                # alien lasers collide with barrier blocks
                for laser in self.alienLasers:
                    if pygame.sprite.spritecollide(laser, self.blocks, True): # on collision with the barrier block, that block removes
                        laser.kill()

                # alien lasers collide with player
                for laser in self.alienLasers:
                    if pygame.sprite.spritecollide(laser, self.player, False): # on collision with the barrier block, that block removes
                        laser.kill()
                        self.lives -= 1
                        self.player.sprite.rect.midbottom = (screenWidth/2, screenHeight)
                        print(f"Player hit by alien laser! Lives: {self.lives}")
                        if self.lives <= 0:
                            pygame.quit()
                            sys.exit()
                            print("Player hit by alien laser! Game Over!")

                #aliens collide with player
                if self.aliens:
                    for alien in self.aliens:
                        pygame.sprite.spritecollide(alien, self.blocks, True)

                        if pygame.sprite.spritecollide(alien, self.player, False): # on collision with the barrier block, that block removes
                            print("ALiens invaded! Game Over!")
                            pygame.quit()
                            sys.exit()

    def drawHearts(self):
        for live in range(self.lives):
            heartPositionX = 500 + (live * 30) # Adjust the x position for each heart based on the number of lives
            window.blit(self.hearts, (heartPositionX, 8))

    def drawScore(self):
        scoreText = self.font.render(f"Score: {self.score}", True, (255, 255, 255)) # Render the score text with white color
        window.blit(scoreText, (10, 10)) # Draw the score text on the window at position (10, 10)
        if self.score >= 4000:
            print("You win!")
            pygame.quit()
            sys.exit()


    # update the state of the game, including player and alien positions
    def updateGame(self):
        self.player.update()
        self.aliens.update(self.alienDirection, self.alienSpeed) # Update the alien positions with a specified direction and speed
        self.aliensBoundaryCheck() # Check if any aliens have reached the boundary of the screen
        self.alienLasers.update() # Update the alien laser positions
        self.collisionChecks() # Check for collisions between lasers and other sprites
        self.drawHearts() # Draw the hearts representing player lives on the window
        self.drawScore() # Draw the score on the window

        self.player.sprite.lasers.draw(window)
        self.player.draw(window) # Draw the player sprite on the window
        self.aliens.draw(window) # Draw the alien sprites on the window
        self.blocks.draw(window) # Draw the barrier blocks on the window
        self.alienLasers.draw(window) # Draw the alien lasers on the window


pygame.init()
screenWidth = 600
screenHeight = 600
window = pygame.display.set_mode((screenWidth, screenHeight))
frames = pygame.time.Clock() #for frame rates of game
game = Game()

# time rfor the aliens to fire lasers, so they won't endup killing player & barries in first few seconds
ALIENS_FIRING_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(ALIENS_FIRING_EVENT, 700)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == ALIENS_FIRING_EVENT:
            game.aliensFiring() # Call the aliensFiring method to fire lasers from the aliens

    window.fill((90, 50, 30))
    game.updateGame() # Update the game state

    pygame.display.flip()
    frames.tick(60)