import pygame
from pygame.sprite import Sprite


class Rain(Sprite):

    def __init__(self, rain_day):
        super().__init__()
        self.screen = rain_day.screen
        self.settings = rain_day.settings
        self.screen_rect = rain_day.screen.get_rect()

        self.image = pygame.image.load('raindrop.jpg').convert_alpha()
        self.image = pygame.transform.scale(self.image,
                                            (self.settings.rain_width,
                                             self.settings.rain_height))
        self.image = pygame.transform.rotate(self.image,
                                             self.settings.rain_roataion)
        self.rgb = pygame.Surface.get_at(self.image, (0, 0))
        self.image.set_colorkey(self.rgb)

        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

    def range(self):
        return (self.rect.x >= self.screen_rect.right or
                self.rect.y >= self.screen_rect.bottom)

    def update(self):
        self.rect.x += self.settings.rain_speed_x
        self.rect.y += self.settings.rain_speed_y
