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
        #shooting sound
    def handle_event(self, event):
        pass

    def update(self):
        self.vy
        self.x += self.vx
        self.y += self.vy
        self.rect.centerx = int(self.x)
        self.rect.centery = int(self.y)
        if self.rect.right < 0 or self.rect.left > 640 or self.rect.bottom < 0 or self.rect.top > 640:
            self.kill()

