import pygame

# Load the sprite sheet assets
RUNNING = [
    pygame.transform.scale(pygame.image.load("Assets/Dino/DinoRun1.png"), (44, 47)),
    pygame.transform.scale(pygame.image.load("Assets/Dino/DinoRun2.png"), (44, 47)),
]

JUMPING = pygame.transform.scale(
    pygame.image.load("Assets/Dino/DinoJump.png"), (44, 47)
)

DUCKING = [
    pygame.transform.scale(pygame.image.load("Assets/Dino/DinoDuck1.png"), (59, 30)),
    pygame.transform.scale(pygame.image.load("Assets/Dino/DinoDuck2.png"), (59, 30)),
]

SMALL_CACTUS = [
    pygame.transform.scale(pygame.image.load("Assets/Cactus/SmallCactus1.png"), (34, 70)),
    pygame.transform.scale(pygame.image.load("Assets/Cactus/SmallCactus2.png"), (68, 70)),
    pygame.transform.scale(pygame.image.load("Assets/Cactus/SmallCactus3.png"), (102, 70)),
]

LARGE_CACTUS = [
    pygame.transform.scale(pygame.image.load("Assets/Cactus/LargeCactus1.png"), (50, 100)),
    pygame.transform.scale(pygame.image.load("Assets/Cactus/LargeCactus2.png"), (100, 100)),
    pygame.transform.scale(pygame.image.load("Assets/Cactus/LargeCactus3.png"), (150, 100)),
]

BIRD = [
    pygame.transform.scale(pygame.image.load("Assets/Bird/Bird1.png"), (46, 40)),
    pygame.transform.scale(pygame.image.load("Assets/Bird/Bird2.png"), (46, 40)),
]

CLOUD = pygame.transform.scale(pygame.image.load("Assets/Other/Cloud.png"), (90, 30))

BG = pygame.transform.scale(pygame.image.load("Assets/Other/Track.png"), (1200, 20))

ICON = pygame.image.load("Assets/Dino/DinoStart.png")
