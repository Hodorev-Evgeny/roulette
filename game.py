import pygame
import math
import random
import sys


pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

CENTER = (WIDTH // 2, HEIGHT // 2)
RADIUS = 250
SECTORS = 8
SECTOR_ANGLE = 360 / SECTORS
FONT = pygame.font.SysFont(None, 30)
BIG_FONT = pygame.font.SysFont(None, 48)

COLORS = [
    (255, 0, 0), (255, 165, 0), (255, 255, 0),
    (0, 128, 0), (0, 255, 255), (0, 0, 255),
    (128, 0, 128), (255, 192, 203)
]

LABELS = [
    "Задания 1", "Задания 2", "Задания 3", "Задания 4",
    "Задания 5", "Задания 6", "Задания 7", "Задания 8"
]

angle = 0
spinning = False
speed = 0

MAX_SPINS = 5
spin_count = 0
last_result = ""

def draw_wheel(surface, angle_offset):
    for i in range(SECTORS):
        start_angle = math.radians(SECTOR_ANGLE * i + angle_offset)
        end_angle = math.radians(SECTOR_ANGLE * (i + 1) + angle_offset)
        points = [CENTER]
        for angle_step in range(int(SECTOR_ANGLE)+1):
            ang = math.radians(angle_step + SECTOR_ANGLE * i + angle_offset)
            x = CENTER[0] + RADIUS * math.cos(ang)
            y = CENTER[1] + RADIUS * math.sin(ang)
            points.append((x, y))

        pygame.draw.polygon(surface, COLORS[i % len(COLORS)], points)
        mid_angle = math.radians(SECTOR_ANGLE * (i + 0.5) + angle_offset)
        text_x = CENTER[0] + (RADIUS / 2) * math.cos(mid_angle)
        text_y = CENTER[1] + (RADIUS / 2) * math.sin(mid_angle)
        label = FONT.render(LABELS[i], True, (0, 0, 0))
        label_rect = label.get_rect(center=(text_x, text_y))
        surface.blit(label, label_rect)

def draw_pointer():
    pygame.draw.polygon(screen, (0, 0, 0), [
        (CENTER[0], CENTER[1] - RADIUS - 20),
        (CENTER[0] - 20, CENTER[1] - RADIUS - 60),
        (CENTER[0] + 20, CENTER[1] - RADIUS - 60),
    ])

def get_selected_sector(current_angle):
    normalized_angle = (360 - current_angle % 360) % 360
    sector_index = int(normalized_angle // SECTOR_ANGLE)
    return sector_index


if __name__ == '__main__':
    running = True
    while running:
        screen.fill((255, 255, 255))
        draw_wheel(screen, angle)
        draw_pointer()
        attempts_text = FONT.render(f"Осталось попыток: {MAX_SPINS - spin_count}", True, (0, 0, 0))
        screen.blit(attempts_text, (20, 20))
        if last_result:
            result_text = FONT.render(f"Вам выпал: {last_result}", True, (0, 100, 0))
            screen.blit(result_text, (20, 60))
        if spin_count >= MAX_SPINS:
            end_text = BIG_FONT.render("Попытки закончились", True, (200, 0, 0))
            end_rect = end_text.get_rect(center=(WIDTH // 2, HEIGHT - 50))
            screen.blit(end_text, end_rect)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and not spinning:
                if spin_count < MAX_SPINS:
                    spinning = True
                    speed = random.uniform(10, 15)
        if spinning:
            angle += speed
            speed *= 0.98
            if speed < 0.1:
                spinning = False
                spin_count += 1
                sector = get_selected_sector(angle)
                last_result = LABELS[sector]
                print(f"Выпал сектор: {LABELS[sector]}")
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()
    sys.exit()