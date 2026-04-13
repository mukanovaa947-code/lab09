import pygame
import math
import datetime

class MickeyClock:
    def __init__(self, screen):
        self.screen = screen
        self.center = (300, 300)

        self.hand_image = pygame.image.load("images/mickey_hand.png")
        self.hand_image = pygame.transform.scale(self.hand_image, (150, 20))

    def draw_hand(self, image, angle, length):
        rotated = pygame.transform.rotate(image, -angle)
        rect = rotated.get_rect(center=self.center)
        self.screen.blit(rotated, rect)

    def update(self):
        now = datetime.datetime.now()

        seconds = now.second
        minutes = now.minute

        # 🔵 углы
        sec_angle = seconds * 6          # 360 / 60
        min_angle = minutes * 6 + seconds * 0.1

        # 🟢 рисуем
        self.draw_hand(self.hand_image, sec_angle, 1)   # left = seconds
        self.draw_hand(self.hand_image, min_angle, 1)   # right = minutes