
import pygame
import math

BULLET_SPEED = 5

class Bullet(pygame.sprite.Sprite):
    def __init__(self, position, vx, vy):
        super().__init__()
        self.org_image = pygame.image.load("weapon_gun.png")
        self.vx = vx
        self.vy = vy
        
        angle_rad = math.atan2(-self.vy, self.vx)
        degrees = math.degrees(angle_rad)
        self.image = pygame.transform.rotate(self.org_image, degrees)
        self.rect = self.image.get_rect(center=position)
        self.x = float(self.rect.centerx)
        self.y = float(self.rect.centery)
        
    def draw(self, screen):
        screen.blit(self.image, self.rect)
        

    def update(self, dt=0.016):
        self.x += self.vx * dt      #dt=0.016 because 1/60= 0.016 so it checks the bullet every frame 
        self.y += self.vy * dt      # self.vy * dt makes sure that the bullet keeps moving per frame
        self.rect.center = (int(self.x), int(self.y))
        if self.rect.right < 0 or self.rect.left > 1920 or self.rect.bottom < 0 or self.rect.top > 1920:
            self.kill() # makes it to where it kills itself after it leaves the screen
