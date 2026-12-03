import math
import random
import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
ENEMY_SPEED_X = 7
ENEMY_SPEED_Y = 67
BULLET_SPEED = 9
GAME_DURATION = 60
COLLISION_DISTANCE = 25
ENEMY_START_Y_MIN = 35
ENEMY_START_Y_MAX = 249
NUM_OF_ENEMIES = 9
pygame.init()
SCREEN = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption("THE SPACE INVADERS GET READY TO ESCAPE ")
clock = pygame.time.Clock()

