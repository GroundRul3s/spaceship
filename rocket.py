import pygame
from time import*
from pygame.locals import*
pygame.init()

WIDTH = 600
HEIGHT = 600

screen= pygame.display.set_mode((WIDTH,HEIGHT))

player_x = 200
player_y = 200

bg = pygame.image.load("space.png")
player = pygame.image.load("rocket.png")
keys =  [False,False,False,False]
#          UP  LEFT  DOWN RIGHT
while player_y < 600:
        screen.blit(bg,(0,0))
        screen.blit(player,(player_x,player_y))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

            if event.type == pygame.KEYDOWN:
                if event.key == K_UP:
                    keys[0] = True
                if event.key == K_LEFT:
                    keys [1] = True
                if event.key == K_DOWN:
                    keys[2] = True
                if event.key == K_RIGHT:
                    keys[3] = True 

            if event.type == pygame.KEYUP:
                if event.key == K_UP:
                    keys[0] = False
                if event.key == K_LEFT:
                    keys [1] = False
                if event.key == K_DOWN:
                    keys[2] = False
                if event.key == K_RIGHT:
                    keys[3] = False

        if keys[0]:
            if player_y > 0:
                player_y -= 10

        elif keys[2]:
            if player_y < 536:
                player_y += 10

        elif keys[1]:
            if player_x > 0:
                player_x -= 10

        elif keys[3]:
            if player_x < 536:
                player_x += 10


        player_y += 1
        sleep(0.05)

print("Game Over")

                      