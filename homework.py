import pygame
pygame.init()
screen_width, screen_height = 640, 480
screen = pygame.display.set_mode((screen_width, screen_height))
white = (255, 255, 255)
green = (8, 255, 12)
black = (0, 0, 0)
rect_w, rect_h = 170, 100
rect_x = (screen_width - rect_w) // 2
rect_y = (screen_height - rect_h) // 2
rect_speed = 7
font = pygame.font.SysFont(None, 36)
text = font.render("My first movable rectangle in my game screen", True, black)
text_rect = text.get_rect(center=(screen_width // 2, 50))
clock = pygame.time.Clock()
FPS = 60
running = True
while running:
    screen.fill(white)
    pygame.draw.rect(screen, green, (rect_x, rect_y, rect_w, rect_h))
    screen.blit(text, text_rect)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and rect_x > 0:
        rect_x -= rect_speed
    if keys[pygame.K_RIGHT] and rect_x < screen_width - rect_w:
        rect_x += rect_speed
    if keys[pygame.K_UP] and rect_y > 0:
        rect_y -= rect_speed
    if keys[pygame.K_DOWN] and rect_y < screen_height - rect_h:
        rect_y += rect_speed
    pygame.display.update()
    clock.tick(FPS)
pygame.quit()