import pygame
import math
import random

class Zombie(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.org_image = pygame.image.load("zoimbie1_hold.png").convert_alpha() #miss spelled zombie in the file its ok
        self.org_image = pygame.transform.scale(self.org_image, (40, 40))
        self.image = self.org_image
        self.x = x
        self.y = y
        self.rect = self.image.get_rect(center=(self.x, self.y))
        self.move_speed = 100
        self.org_image.set_colorkey((255, 255, 255))
    def rotate_image(self,angle):
        degrees = -math.degrees(angle)
        self.image = pygame.transform.rotate(self.org_image, degrees)
        self.rect = self.image.get_rect(center=(int(self.x), int(self.y)))
    def move(self, player_pos, dt):
        player_x, player_y = player_pos
        angle = math.atan2(player_y - self.y, player_x - self.x)
        self.x += math.cos(angle) * self.move_speed * dt      #takes the position of the player and moves towards it per frame 
        self.y += math.sin(angle) * self.move_speed * dt
        self.rect.center = (self.x, self.y)
        self.rotate_image(angle) #makes it actually rotate tawrd the player  

def spawn_zombie(screen_width, screen_height):
    side = random.choice(['left', 'right', 'top', 'bottom'])
    if side == 'left':
        spawn_x = random.randint(-60, -20)
        spawn_y = random.randint(0, screen_height)
    elif side == 'right':
        spawn_x = random.randint(screen_width + 20, screen_width + 60)
        spawn_y = random.randint(0, screen_height)
    elif side == 'top':
        spawn_x = random.randint(0, screen_width)
        spawn_y = random.randint(-60, -20)
    elif side == 'bottom':
        spawn_x = random.randint(0, screen_width)
        spawn_y = random.randint(screen_height + 20, screen_height + 60)
        
    return Zombie(spawn_x, spawn_y)
    
def spawn_wave(wave_number, screen_width, screen_height):
    wave_group = pygame.sprite.Group()
    zombie_count = 3 + (wave_number * 2) #makes it to where every round there are more zombies pretty much straight from the alien part of the book
    for zombie in range(zombie_count):
        wave_group.add(spawn_zombie(screen_width, screen_height))
    return wave_group


        
    


    
