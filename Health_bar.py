import pygame

class HealthBar:
    def __init__(self, screen, player):
        self.screen = screen
        self.screen_rect = screen.get_rect()
        self.player = player
        self.width = 200
        self.height = 24
        self.bg_color = (60, 60, 60)          
        self.healthy_color = (50, 205, 50)    
        self.damaged_color = (220, 40, 40)  
        self.border_color = (255, 255, 255)
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.topleft = (20, 20)
        self.prep_health()

    def prep_health(self):
        health_ratio = max(0, self.player.hp / self.player.max_hp)
        fill_width = int(self.width * health_ratio)
        self.health_rect = pygame.Rect(self.rect.left, self.rect.top, fill_width, self.height)
        if self.player.hp == self.player.max_hp:
            self.fill_color = self.healthy_color    #makes the whole bar red when at full health
        else:
            self.fill_color = self.damaged_color # makes the bar red when damaged

    def draw(self):
        self.prep_health()
        pygame.draw.rect(self.screen, self.bg_color, self.rect)
        if self.player.hp > 0:
            pygame.draw.rect(self.screen, self.fill_color, self.health_rect) #draws the health which is dependent on damage 
        pygame.draw.rect(self.screen, self.border_color, self.rect, 2) # this draws the boarders and back rounds
