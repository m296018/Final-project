import pygame
from player import *
from bullet import *
import sys
import math

pygame.init()
clock = pygame.time.Clock() 
screen = pygame.display.set_mode((640,640))
player = Player((300,300))
bullets_group = pygame.sprite.Group()

bullets = 9
bonus_bullet = 0
BULLET_SPEED = 10

running = True 
while running: 
    dt = clock.tick(60) / 1000.0 
    mouse_pos = pygame.mouse.get_pos()
    
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT: 
            pygame.quit() 
            sys.exit() 
            
        player.handle_event(event)
            
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1: 
            if bullets > 0 and not player.is_reloading:
                cursor_x, cursor_y = mouse_pos
                player_x, player_y = player.rect.centerx, player.rect.centery
                angle = math.atan2(cursor_y - player_y, cursor_x - player_x) 
                barrel_length = 20
                spawn_x = player_x + math.cos(angle) * barrel_length
                spawn_y = player_y + math.sin(angle) * barrel_length
                vx = math.cos(angle) * BULLET_SPEED 
                vy = math.sin(angle) * BULLET_SPEED 
                new_bullet = Bullet((spawn_x, spawn_y), vx, vy)
                bullets_group.add(new_bullet)
                bullets -= 1
                
            elif bullets <= 0 and not player.is_reloading:
                player.start_reload()

    player.update(dt, mouse_pos) 
    bullets_group.update()
    
    if player.is_reloading and player.check_reload_complete():
        bullets = 9 + bonus_bullet

    screen.fill((255,255,255))
    
    bullets_group.draw(screen) 
    player.draw(screen)
    
    pygame.display.flip()
