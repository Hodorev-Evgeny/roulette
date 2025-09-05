import pygame as pg
from game import Button
from game import text

pg.init()
size = width, height = 800, 600
screen = pg.display.set_mode(size)
all_sprites = pg.sprite.Group()

text = text.Text('Game', (100, 255, 100))
text.draw(screen)

Button(all_sprites)
all_sprites.draw(screen)

if __name__ == '__main__':
    pg.display.flip()
    while pg.event.wait().type != pg.QUIT:
        pass

    pg.quit()