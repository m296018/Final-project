import pygame
import random

TS = 64
WS = 64

def draw_background(screen):
        
    water = pygame.image.load(tile_01.png)
    for y in range(WS):
        for x in range(WS):
            screen.blit(water,(x*TS,y*TS))

    sand = pygame.image.load("tile_06.png")
    for x in range(WS):
        screen.blit(sand, (x*TS,(WS-1)*TS))

    
