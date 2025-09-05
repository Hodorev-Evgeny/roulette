import pygame
import pygame as pg


class Button(pg.sprite.Sprite):
    image = pygame.image.load('data/button.png')

    def __init__(self, *groups):
        super().__init__(*groups)
        self.image = Button.image
        self.rect = self.image.get_rect()
        self.rect.x = 300
        self.rect.y = 300
        self.image = pg.transform.scale(self.image,(200,100))