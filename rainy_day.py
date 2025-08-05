from typing import Any
import pygame
import sys
import random

from background import Background
from settings import Settings
from rain import Rain


class RainDay:

    def __init__(self):
        pygame.init()

        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Rainy Day")

        self.background = Background(self)
        self.rain = pygame.sprite.Group()

    def run(self):
        while True:
            self.background.scrollbackground()
            self.creat_rain_drop()
            self._check_events()
            self._update_rain()
            self._update_screen()
            self.clock.tick(120)

    def _check_events(self):
        value = 0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self.check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self.check_keyup_events(event)

    def check_keydown_events(self, event):
        if event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
            sys.exit()
        elif event.key == pygame.K_UP:
            self.settings.rain_speed_y += 1
        elif event.key == pygame.K_DOWN:
            self.settings.rain_speed_y -= 1

    def check_keyup_events(self, event):
        if event.key == pygame.K_UP:
            pass
        elif event.key == pygame.K_DOWN:
            pass

    def creat_rain_drop(self):
        rain = Rain(self)
        rain_width, rain_height = rain.rect.size

        rain_pos_x = random.randint(0, self.settings.screen_width)
        rain_pos_y = random.randint(-self.settings.screen_height,
                                    0)
        self._rain_drop(rain_pos_x, rain_pos_y)

    def _rain_drop(self, rain_pos_x, rain_pos_y):
        rain = Rain(self)
        rain.rect.x = rain_pos_x
        rain.rect.y = rain_pos_y
        self.rain.add(rain)

    def _update_rain(self):
        self.rain.update()

        for rain in self.rain.copy():
            if rain.range():
                self.rain.remove(rain)
        print(len(self.rain))

    def _update_screen(self):
        self.rain.draw(self.screen)
        pygame.display.flip()


if __name__ == '__main__':
    rd = RainDay()
    rd.run()
