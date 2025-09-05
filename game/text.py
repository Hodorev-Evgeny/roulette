import pygame as pg


class Text:
    def __init__(self, text, color):
        self.text = text
        self.color = color

    def draw(self, screen):
        screen.fill((0, 0, 0))
        font = pg.font.Font(None, 50)
        text = font.render(self.text, True, self.color)
        screen.blit(text, (350, 200))