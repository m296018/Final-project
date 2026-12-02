import pygame
import random

class WorldMap:
    def __init__(self, screen_width, screen_height):
        self.TS = 64
        self.cols = (screen_width // self.TS) + 1
        self.rows = (screen_height // self.TS) + 1  

        self.sand_tile = pygame.image.load("tile_06.png").convert()
        self.sand_tile = pygame.transform.scale(self.sand_tile, (self.TS, self.TS))

        self.grass_tile = pygame.image.load("tile_01.png").convert()
        self.grass_tile = pygame.transform.scale(self.grass_tile, (self.TS, self.TS))
        self.map_surface = pygame.Surface((screen_width, screen_height))
        self.build_map()

    def build_map(self):
        for y in range(self.rows):
            for x in range(self.cols):
                self.map_surface.blit(self.sand_tile, (x * self.TS, y * self.TS))

        for y in range(2, self.rows - 2):
            for x in range(2, self.cols - 2):
                self.map_surface.blit(self.grass_tile, (x * self.TS, y * self.TS))

    def draw(self, screen):
        screen.blit(self.map_surface, (0, 0))
