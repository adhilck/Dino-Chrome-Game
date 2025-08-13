import pygame
import random
from Dino import Dino
from Obstacles import Cactus, Bird
from LoadImages import BG, CLOUD
from Cloud import Cloud
from Scoreboard import Scoreboard

class Game:
    def __init__(self):
        pygame.init()
        self.SCREEN = pygame.display.set_mode((1200, 600))
        pygame.display.set_caption("Chrome Dino AI")
        self.clock = pygame.time.Clock()
        self.running = True
        self.player = Dino()
        self.cloud = Cloud()
        self.obstacles = []
        self.bg_x_pos = 0
        self.scoreboard = Scoreboard()
        self.font = pygame.font.Font(None, 36)
        self.game_speed = 20
        self.episodes = 2000

    def reset(self):
        self.player = Dino()
        self.obstacles = []
        self.scoreboard.reset()
        self.bg_x_pos = 0
        self.cloud = Cloud()
        self.game_speed = 20

    def create_obstacle(self):
        if len(self.obstacles) == 0:
            if random.randint(0, 2) == 0:
                self.obstacles.append(Cactus())
            else:
                self.obstacles.append(Bird())

    def update_game(self, moves):
        userInput = [0, 0, 0]
        if moves == 0:
            userInput[0] = 1
        elif moves == 1:
            userInput[1] = 1
        else:
            userInput[2] = 1

        self.player.update(userInput)
        for obstacle in self.obstacles:
            obstacle.update(self.obstacles, self.game_speed)

        if len(self.obstacles) > 0 and self.player.dino_rect.colliderect(self.obstacles[0].rect):
            self.player.done = True

        self.cloud.update(self.game_speed)
        self.scoreboard.update(self.game_speed)
        self.create_obstacle()

    def draw_game(self):
        self.SCREEN.fill((255, 255, 255))

        # Draw background
        self.SCREEN.blit(BG, (self.bg_x_pos, 500))
        self.SCREEN.blit(BG, (self.bg_x_pos + 1200, 500))
        self.bg_x_pos -= self.game_speed
        if self.bg_x_pos <= -1200:
            self.bg_x_pos = 0

        self.player.draw(self.SCREEN)
        self.cloud.draw(self.SCREEN)
        for obstacle in self.obstacles:
            obstacle.draw(self.SCREEN)
        self.scoreboard.draw(self.SCREEN)

        pygame.display.update()

    def play_auto(self):
        for episode in range(self.episodes):
            self.reset()
            state = self.player.get_state(self.obstacles)

            while not self.player.done and self.running:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.running = False

                action = self.player.act(state)
                self.update_game(moves=action)
                self.draw_game()
                next_state = self.player.get_state(self.obstacles)

                reward = 1
                if self.player.done:
                    reward = -100

                self.player.remember(state, action, reward, next_state, self.player.done)
                self.player.replay(batch_size=32)
                state = next_state
                self.clock.tick(30)

        pygame.quit()
