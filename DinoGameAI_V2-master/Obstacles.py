import pygame
import random
from LoadImages import SMALL_CACTUS, LARGE_CACTUS, BIRD

class Obstacle:
    def __init__(self, image, type):
        self.image = image
        self.type = type
        self.rect = self.image[self.type].get_rect()
        self.rect.x = 600

    def update(self, obstacles, game_speed):
        self.rect.x -= game_speed
        if self.rect.x < -self.rect.width:
            obstacles.remove(self)

    def draw(self, screen):
        screen.blit(self.image[self.type], self.rect)

class Cactus(Obstacle):
    def __init__(self, cactus_type):
        self.type = random.randint(0, 2)
        if cactus_type == SMALL_CACTUS:
            image = SMALL_CACTUS
        else:
            image = LARGE_CACTUS
        super().__init__(image, self.type)
        self.rect.y = 325 if cactus_type == SMALL_CACTUS else 300

class Bird(Obstacle):
    def __init__(self, image_list):
        self.index = 0
        self.image = image_list
        self.rect = self.image[self.index].get_rect()
        self.rect.x = 600
        self.rect.y = random.choice([250, 270, 290])

    def update(self, obstacles, game_speed):
        self.rect.x -= game_speed
        if self.rect.x < -self.rect.width:
            obstacles.remove(self)
        self.index += 1
        if self.index >= len(self.image):
            self.index = 0

    def draw(self, screen):
        screen.blit(self.image[self.index], self.rect)
