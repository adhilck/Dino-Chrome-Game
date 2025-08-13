import pygame
from LoadImages import RUNNING, JUMPING, DUCKING
import numpy as np
from DQNAgent import DQNAgent

class Dino:
    def __init__(self):
        self.duck_img = DUCKING
        self.run_img = RUNNING
        self.jump_img = JUMPING

        self.image = self.run_img[0]
        self.dino_rect = self.image.get_rect()
        self.dino_rect.x = 80
        self.dino_rect.y = 310

        self.dino_run = True
        self.dino_jump = False
        self.dino_duck = False
        self.jump_vel = 8.5
        self.step_index = 0

        self.done = False
        self.agent = DQNAgent(state_size=6, action_size=3)
        self.state_size = 6
        self.action_size = 3

    def update(self, move):
        if len(move) != 3:
            return

        if move[0] == 1 and not self.dino_jump:
            self.dino_run = True
            self.dino_duck = False
        elif move[1] == 1 and not self.dino_jump:
            self.dino_duck = True
            self.dino_run = False
        elif move[2] == 1 and not self.dino_jump:
            self.dino_jump = True
            self.dino_run = False
            self.dino_duck = False

        if self.dino_run:
            self.run()
        elif self.dino_duck:
            self.duck()
        elif self.dino_jump:
            self.jump()

        if self.step_index >= 10:
            self.step_index = 0

    def run(self):
        self.image = self.run_img[self.step_index // 5]
        self.dino_rect = self.image.get_rect()
        self.dino_rect.x = 80
        self.dino_rect.y = 310
        self.step_index += 1

    def duck(self):
        self.image = self.duck_img[self.step_index // 5]
        self.dino_rect = self.image.get_rect()
        self.dino_rect.x = 80
        self.dino_rect.y = 340
        self.step_index += 1

    def jump(self):
        self.image = self.jump_img
        if self.dino_jump:
            self.dino_rect.y -= self.jump_vel * 4
            self.jump_vel -= 0.8
        if self.jump_vel < -8.5:
            self.dino_jump = False
            self.jump_vel = 8.5

    def draw(self, screen):
        screen.blit(self.image, (self.dino_rect.x, self.dino_rect.y))

    def get_state(self, obstacles):
        if len(obstacles) > 0:
            obstacle = obstacles[0]
            obstacle_x = obstacle.rect.x
            obstacle_y = obstacle.rect.y
            obstacle_width = obstacle.rect.width
            obstacle_height = obstacle.rect.height
        else:
            obstacle_x, obstacle_y, obstacle_width, obstacle_height = 1200, 0, 0, 0

        return np.array([
            self.dino_rect.y,
            self.jump_vel,
            obstacle_x,
            obstacle_y,
            obstacle_width,
            obstacle_height
        ])

    def act(self, state):
        return self.agent.act(state)

    def remember(self, state, action, reward, next_state, done):
        self.agent.remember(state, action, reward, next_state, done)

    def replay(self, batch_size):
        self.agent.replay(batch_size)
