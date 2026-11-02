import pygame
import math
import random

class zombie(pygame.sprite.Sprite):
    def __init__(self, position):
        super().__init__()
        self.org_image = pygame.image.load("zombie.png") 
        self.reload_image = pygame.image.load("damaged_zombie.png")
        self.image = self.org_image



    
