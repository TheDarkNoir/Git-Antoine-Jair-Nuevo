import pygame
import random

# Configuración básica
pygame.font.init()
s_width = 800
s_height = 700
play_width = 300  # 300 // 10 = 30 ancho por bloque
play_height = 600  # 600 // 20 = 20 alto por bloque
block_size = 30

top_left_x = (s_width - play_width) // 2
top_left_y = s_height - play_height

# Formas 
S = [['.....', '.....', '..00.', '.00..', '.....'], ['.....', '..0..', '..00.', '...0.', '.....']]
Z = [['.....', '.....', '.00..', '..00.', '.....'], ['.....', '..0..', '.00..', '.0...', '.....']]
I = [['..0..', '..0..', '..0..', '..0..', '.....'], ['.....', '0000.', '.....', '.....', '.....']]
O = [['.....', '.....', '.00..', '.00..', '.....']]
J = [['.....', '.0...', '.000.', '.....', '.....'], ['.....', '..00.', '..0..', '..0..', '.....']]
L = [['.....', '...0.', '.000.', '.....', '.....'], ['.....', '..0..', '..0..', '..00.', '.....']]
T = [['.....', '..0..', '.000.', '.....', '.....'], ['.....', '..0..', '..00.', '..0..', '.....']]

shapes = [S, Z, I, O, J, L, T]
shape_colors = [(0, 255, 0), (255, 0, 0), (0, 255, 255), (255, 255, 0), (255, 165, 0), (0, 0, 255), (128, 0, 128)]

# ---  (VELOCIDAD) ---
velocidad_juego = 0.30 

def main_menu(win):
    run = True
    while run:
        win.fill((0,0,0))
        font = pygame.font.SysFont('comicsans', 60)
        label = font.render('Presiona tecla para jugar', 1, (255,255,255))
        win.blit(label, (top_left_x + play_width / 2 - (label.get_width() / 2), 200))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.KEYDOWN:
                # Iniciar juego (lógica simplificada para el commit)
                print("Iniciando juego...") 
    pygame.quit()

win = pygame.display.set_mode((s_width, s_height))
pygame.display.set_caption('Tetris - Actividad SENA')
main_menu(win)
