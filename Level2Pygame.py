import pygame
import sys

# Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("French Phrases Fade Animation")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 48, bold=True)

# French phrases to display with meanings
phrases = [
    "un",                         # one
    "deux",                       # two
    "trois",                      # three
    "quatre",                     # four
    "cinq",                       # five
    "six",                        # six
    "sept",                       # seven
    "huit",                       # eight
    "neuf",                       # nine
    "dix",                        # ten
    "Bonjour, comment ça va ?",   # Hello, how are you?
    "Merci beaucoup !",           # Thank you very much!
    "S'il vous plaît, où est la bibliothèque ?",  # Please, where is the library?
    "Oui, j'aime le chocolat.",   # Yes, I like chocolate.
    "Non, je ne parle pas anglais.",  # No, I do not speak English.
    "Excusez-moi, où sont les toilettes ?",  # Excuse me, where are the restrooms?
    "Je ne comprends pas ce que vous dites.",  # I do not understand what you are saying.
    "Parlez-vous français ?",     # Do you speak French?
    "Comment ça va aujourd'hui ?" # How are you today?
]

# Generate colorful backgrounds
def get_background(index):
    colors = [
        (255, 100, 100), (100, 255, 100), (100, 100, 255),
        (255, 255, 100), (255, 100, 255), (100, 255, 255),
        (200, 150, 255), (255, 200, 150), (150, 255, 200),
        (200, 255, 150)
    ]
    return colors[index % len(colors)]

# Fade function
def fade_text(text, bg_color):
    alpha = 0
    fade_speed = 5
    text_surface = font.render(text, True, (255, 255, 255))
    text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2))

    # Fade in
    while alpha < 255:
        screen.fill(bg_color)
        temp_surface = text_surface.copy()
        temp_surface.set_alpha(alpha)
        screen.blit(temp_surface, text_rect)
        pygame.display.flip()
        alpha += fade_speed
        clock.tick(60)

    # Hold
    pygame.time.delay(1000)

    # Fade out
    while alpha > 0:
        screen.fill(bg_color)
        temp_surface = text_surface.copy()
        temp_surface.set_alpha(alpha)
        screen.blit(temp_surface, text_rect)
        pygame.display.flip()
        alpha -= fade_speed
        clock.tick(60)

# Main loop
for i, phrase in enumerate(phrases):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    fade_text(phrase, get_background(i))

pygame.quit()