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
            for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    player.moving_right = True
                elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    player.moving_left = True
                elif event.key == pygame.K_UP or event.key == pygame.K_w:
                    player.moving_up = True
                elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                    player.moving_down = True
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    player.moving_right = False
                elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    player.moving_left = False
                elif event.key == pygame.K_UP or event.key == pygame.K_w:
                    player.moving_up = False
                elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                    player.moving_down = False

        elif event.type == pygame.KEYUP:
            if event.key in (pygame.K_w, pygame.K_s):
                self.speed_y = 0
            elif event.key in (pygame.K_a, pygame.K_d):
                self.speed_x = 0

    def update(self, dt, mouse_pos):
        if self.is_reloading:
            self.reload_timer -= dt
        self.pos.x += self.speed_x * self.move_speed * dt
        self.pos.y += self.speed_y * self.move_speed * dt
        self.angle = self.get_angle(mouse_pos)
        self.rotate_image()
   # def damaged(self):
     #   if not self.is_damaged:
        #    self.is_damaged = True
    #def add_health(self):
       # if self.is_damaged:
         #   self.is_damaged=False
    def add_bullet(self):
        bullet+=1
        
        
            
