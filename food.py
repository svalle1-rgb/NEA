import pygame
import math
class Food():
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 4
        self.isEaten = False

    def draw(self, screen):
            pygame.draw.circle(
                screen,
                (255, 165, 0),
                (int(self.x), int(self.y)),
                4
            )

