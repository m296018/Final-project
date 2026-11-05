import pygame
import math
 

class Player(pygame.sprite.Sprite):
    def __init__(self, position):
        super().__init__()
        self.org_image = pygame.image.load("robot1_gun.png") 
        self.reload_image = pygame.image.load("robot1_reload.png")
        self.image = self.org_image
        self.rect = self.image.get_rect(center=position)
        self.pos = pygame.math.Vector2(position)
        self.angle = 0
        self.is_reloading = False
        self.reload_duration = 1.25
        self.reload_timer = 0.0
        self.speed_x = 0
        self.speed_y = 0
    def handle_event(self, event):
        pass

    def get_angle(self, mouse_position):
        delta_y = mouse_position[1] - self.pos.y
        delta_x = mouse_position[0] - self.pos.x
        rad_angle = math.atan2(delta_y, delta_x)
        return -math.degrees(rad_angle)

    def rotate_image(self):
        base_image = self.reload_image if self.is_reloading else self.org_image
        self.image = pygame.transform.rotate(base_image, self.angle)

        self.rect = self.image.get_rect(center=(int(self.pos.x), int(self.pos.y)))

    def start_reload(self):
        if not self.is_reloading:
            self.is_reloading = True
            self.reload_timer = self.reload_duration

    def check_reload_complete(self):
        if self.is_reloading and self.reload_timer <= 0:
            self.is_reloading = False
            return True
        return False

        
       

    def update(self, dt, mouse_pos):
        if self.is_reloading:
            self.reload_timer -= dt
        self.angle = self.get_angle(mouse_pos)
        self.rotate_image()
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    player.speed_y = -2  
                elif event.key == pygame.K_s:
                    player.speed_y = 2
                elif event.key == pygame.K_a:
                    player.speed_x = -2
                elif event.key == pygame.K_d:
                    player.speed_x = 2

                if event.type == pygame.KEYUP:
                    if event.key in (pygame.K_w, pygame.K_s):
                        player.speed_y = 0 
                    elif event.key in (pygame.K_a, pygame.K_d):
                        player.speed_x = 0
            
    def draw(self,screen):
        screen.blit(self.image,self.rect)
