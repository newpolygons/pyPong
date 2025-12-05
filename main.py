import pygame
import time

pygame.init()

screen = pygame.display.set_mode((1000, 800))

running = True

ball = pygame.image.load("assets/ball.gif")

rect = ball.get_rect()
speed = [1, 1]
pygame.draw.rect(screen, rect, 1)
screen.blit(ball, rect)
while running:
    for event in pygame.event.get():
        print(event)
        pygame.display.update()
        if event.type == pygame.QUIT:
            running = False


pygame.quit()