import pygame
import time
import sys

# Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 1080,720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("French Basics")

# Colors
colors = [(255, 99, 71), (135, 206, 250), (255, 215, 0), (144, 238, 144), (255, 182, 193),
          (173, 216, 230), (255, 160, 122), (221, 160, 221), (240, 230, 140), (152, 251, 152)]

# Fonts
font_title = pygame.font.SysFont("comicsansms", 48)
font_phrase = pygame.font.SysFont("comicsansms", 40)

# Phrases
phrases = [
    "Bonjour → Hello",
    "Merci → Thank you",
    "S'il vous plaît → Please",
    "Oui → Yes",
    "Non → No",
    "Excusez-moi → Excuse me",
    "Je ne comprends pas → I don't understand",
    "Parlez-vous anglais? → Do you speak English?",
    "Comment ça va? → How are you?",
    "Au revoir → Goodbye"
    "ami → friend",
    "famille → family",
    "école → school",
    "maison → house",
    "nourriture → food",
    "eau → water",
    "livre → book",
    "voiture → car",
    "chien → dog",
    "chat → cat"
]

def fade_text(text, font, color, y_pos):
    for alpha in range(0, 256, 5):
        screen.fill((30, 30, 30))
        title = font_title.render("Welcome to French Basics", True, (255, 255, 255))
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 50))
        phrase = font.render(text, True, color)
        phrase.set_alpha(alpha)
        screen.blit(phrase, (WIDTH//2 - phrase.get_width()//2, y_pos))
        pygame.display.update()
        pygame.time.delay(30)

    time.sleep(1)

    for alpha in range(255, -1, -5):
        screen.fill((30, 30, 30))
        title = font_title.render("Welcome to French Basics", True, (255, 255, 255))
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 50))
        phrase = font.render(text, True, color)
        phrase.set_alpha(alpha)
        screen.blit(phrase, (WIDTH//2 - phrase.get_width()//2, y_pos))
        pygame.display.update()
        pygame.time.delay(30)

# Main loop
try:
    for i, phrase in enumerate(phrases):
        fade_text(phrase, font_phrase, colors[i % len(colors)], HEIGHT//2)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
finally:
    pygame.quit()