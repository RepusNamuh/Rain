import pygame


class Background:
    def __init__(self, rain_day):

        self.screen = rain_day.screen
        self.settings = rain_day.settings

        self.bg = pygame.image.load('rainyday.jpg').convert_alpha()

        self.bg = pygame.transform.scale(self.bg,
                                         (self.settings.screen_width,
                                             self.settings.screen_height))
        self.bg_mirror = pygame.transform.flip(self.bg, True, False)
        self.x_pos = 0

    def scrollbackground(self):
        self.screen.blit(self.bg, (self.x_pos, 0))

        self.screen.blit(self.bg_mirror, (self.x_pos + self.bg.get_width(), 0))

        self.screen.blit(self.bg, (self.x_pos + 2 * self.bg.get_width(), 0))

        self.x_pos -= self.settings.bg_speed

        if self.x_pos <= 2 * -self.bg.get_width():
            self.x_pos = 0
