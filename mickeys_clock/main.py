import pygame
from clock import MickeyClock

pygame.init()

screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Mickey Clock")

clock = pygame.time.Clock()
mickey = MickeyClock(screen)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))  # белый фон

    mickey.update()

    pygame.display.flip()
    clock.tick(1)  # обновление каждую секунду

pygame.quit()