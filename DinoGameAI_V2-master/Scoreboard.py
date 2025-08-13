import pygame

class Scoreboard:
    def __init__(self):
        self.font = pygame.font.Font(None, 36)
        self.score = 0
        self.high_score = 0

    def update(self, game_speed):
        self.score += 1
        if self.score % 100 == 0:
            game_speed += 1
        return game_speed

    def draw(self, screen):
        score_text = self.font.render(f"Score: {self.score}", True, (0, 0, 0))
        score_rect = score_text.get_rect()
        score_rect.topleft = (10, 10)
        screen.blit(score_text, score_rect)

        high_score_text = self.font.render(f"High Score: {self.high_score}", True, (0, 0, 0))
        high_score_rect = high_score_text.get_rect()
        high_score_rect.topleft = (10, 40)
        screen.blit(high_score_text, high_score_rect)

    def update_high_score(self):
        if self.score > self.high_score:
            self.high_score = self.score

    def draw_restart(self, screen):
        restart_text = self.font.render("Press any key to restart", True, (0, 0, 0))
        restart_rect = restart_text.get_rect(center=(600, 200))
        screen.blit(restart_text, restart_rect)

    def reset(self):
        pass
