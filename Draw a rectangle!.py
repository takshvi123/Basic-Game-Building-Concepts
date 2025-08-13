import pygame
pygame.init
screen=pygame.display.set_mode((1000,650))
pygame.display.set_caption("Rectangle")
green=(8,255,12)
cream=(255,250,205)
rect_x=250
r_y=350
r_w=170
r_h=100
clock = pygame.time.Clock()
FPS = 60
running=True
while running :
    screen.fill(cream)
    pygame.draw.rect(screen,green,(rect_x,r_y,r_w,r_h))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    keys=pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        rect_x=rect_x-7
    if keys[pygame.K_RIGHT]:
        rect_x=rect_x+7
    if keys[pygame.K_UP]:
        r_y=r_y-7
    if keys[pygame.K_DOWN]:
        r_y=r_y+7
    
    pygame.display.update()
    clock.tick(FPS)
pygame.quit()