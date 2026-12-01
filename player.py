import pygame
import math

class Player(pygame.sprite.Sprite):
    def __init__(self, position):
        super().__init__()
        self.org_image = pygame.image.load("robot1_gun.png")
        self.reload_image = pygame.image.load("robot1_reload.png")
        self.damaged_image = pygame.image.load("damaged_player.png")
        self.image = self.org_image
        self.rect = self.image.get_rect(center=position)
        self.pos = pygame.math.Vector2(position)
        self.angle = 0
        self.is_reloading = False
        self.reload_duration = 1.25
        self.reload_timer = 0
        self.speed_x = 0
        self.speed_y = 0
        self.move_speed = 150
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False      
        self.moving_down = False
        self.max_hp = 2
        self.hp = self.max_hp
        self.is_damaged = False
        self.invuln_timer = 0
        self.invuln_duration = 1.0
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

    def move(self, event):
        if event.type == pygame.KEYDOWN:                         
            if event.key == pygame.K_d:
                self.moving_right = True                         
            elif event.key == pygame.K_a:                        
                self.moving_left = True                          
            elif event.key == pygame.K_w:                        
                self.moving_up = True                            
            elif event.key == pygame.K_s:                        
                self.moving_down = True
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_d:                          
                self.moving_right = False                        
            elif event.key == pygame.K_a:                        
                self.moving_left = False                         
            elif event.key == pygame.K_w:                        
                self.moving_up = False                           
            elif event.key == pygame.K_s:
                self.moving_down = False 

    def update(self, dt, mouse_pos,screen_width=1260, screen_height=726):
        if self.is_reloading:
            self.reload_timer -= dt
        self.speed_x = int(self.moving_right) - int(self.moving_left)
        self.speed_y = int(self.moving_down) - int(self.moving_up)
        if self.speed_x < 0 and self.pos.x <= self.rect.width / 2:
            self.speed_x = 0
        elif self.speed_x > 0 and self.pos.x >= screen_width - self.rect.width / 2:
            self.speed_x = 0
        if self.speed_y < 0 and self.pos.y <= self.rect.height / 2:
            self.speed_y = 0
        elif self.speed_y > 0 and self.pos.y >= screen_height - self.rect.height / 2:
            self.speed_y = 0
        self.pos.x += self.speed_x * self.move_speed * dt
        self.pos.y += self.speed_y * self.move_speed * dt
        self.angle = self.get_angle(mouse_pos)
        self.rotate_image()
        if self.invuln_timer > 0:
            self.invuln_timer -= dt
    def add_bullet(self):
        bullet+=1
    def take_damage(self):
        if self.invuln_timer <= 0 and self.hp > 0:
            self.hp -= 1
            self.invuln_timer = self.invuln_duration
            if self.hp == 1:
                self.is_damaged = True

    def add_health(self):
        if self.hp < self.max_hp:
            self.hp += 1
            if self.hp == self.max_hp:
                self.is_damaged = False
        
            
