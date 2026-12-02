import pygame
from player import *
from bullet import *
from world_map import *
import sys
import math
from zombie import*
from Health_bar import *
from utilitys import *
pygame.init()
pygame.mixer.init()
clock = pygame.time.Clock() 
SCREEN_WIDTH = 1260
SCREEN_HEIGHT = 726
kills=0
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Surviver")
player = Player((630,363))
bullets_group = pygame.sprite.Group()
zombie_group=pygame.sprite.Group()
zombie_spawner = pygame.USEREVENT + 1
pygame.time.set_timer(zombie_spawner, 2000) 
player = Player((630, 363))
health_bar = HealthBar(screen, player)
world_map = WorldMap(SCREEN_WIDTH, SCREEN_HEIGHT)
#import sounds(shooting,reload,zombie)

bullets = 9
bonus_bullet = 0
BULLET_SPEED = 600 
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            pygame.quit()
            sys.exit()
    color = (1, 200, 220)
    screen.fill(color)
    screen.blit(big_text, big_text_rect)
    screen.blit(text, text_rect)
    screen.blit(quit_text,quit_text_rect)
    pygame.display.flip()
    clock.tick(60)
running=True
while running: 
    dt = clock.tick(60) / 1000.0 
    mouse_pos = pygame.mouse.get_pos()
    
    absolute_mouse_x = mouse_pos[0]
    absolute_mouse_y = mouse_pos[1]
    absolute_mouse_tuple = (absolute_mouse_x, absolute_mouse_y)
    
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT: 
            pygame.quit() 
            sys.exit() 
        player.move(event)    
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1: 
            if bullets > 0 and not player.is_reloading:
                player_x, player_y = player.rect.centerx, player.rect.centery
                
                angle = math.atan2(absolute_mouse_y - player_y, absolute_mouse_x - player_x) 
                barrel_length = 20
                spawn_x = player_x + math.cos(angle) * barrel_length
                spawn_y = player_y + math.sin(angle) * barrel_length
                
                vx = math.cos(angle) * BULLET_SPEED 
                vy = math.sin(angle) * BULLET_SPEED 
                
                new_bullet = Bullet((spawn_x, spawn_y), vx, vy)
                bullets_group.add(new_bullet)
                #play shooting sound
                bullets -= 1
                
            elif (bullets <= 0 and not player.is_reloading):
                player.start_reload()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                player.start_reload()
                #play reload sound
        if event.type == zombie_spawner:
            new_zombie = spawn_zombie(SCREEN_WIDTH, SCREEN_HEIGHT)
            zombie_group.add(new_zombie)
    
    if player.is_reloading and player.check_reload_complete():
        bullets = 9 + bonus_bullet
    for zombie in zombie_group:
        zombie.move(player.rect.center, dt)
    world_map.draw(screen)
    player.update(dt, absolute_mouse_tuple)
    bullets_group.update(dt)
    bullets_group.draw(screen)
    zombie_group.update(dt)
    if pygame.sprite.spritecollide(player, zombie_group, False):
        player.take_damage()
    if player.hp <= 0:
        running = False
    kill = pygame.sprite.groupcollide(zombie_group, bullets_group, True, True)
    kills += len(kill)
    zombie_group.draw(screen)
    screen.blit(player.image,(player.rect.x, player.rect.y))
    health_bar.draw()
    pygame.display.flip()
end_score_text, end_score_text_rect = get_end_score(kills)
running=True    
while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            pygame.quit()
            sys.exit()
    
    screen.fill((240, 1, 1))
    screen.blit(end_big_text, end_big_text_rect)
    screen.blit(end_text, end_text_rect)
    screen.blit(end_score_text, end_score_text_rect)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
