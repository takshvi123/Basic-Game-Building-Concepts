import pygame
pygame.init
screen=pygame.display.set_mode((600,650))
pygame.display.set_caption("Rectangle")
Soft_Purple= (185, 155, 225)
Peach=(255, 220, 185)
Pink=(255, 185, 195)
running=True
while running :
    screen.fill(Soft_Purple)
    pygame.draw.circle(screen,Pink,(250,250),100)
    pygame.draw.circle(screen,Peach,(350,400),123,10)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    pygame.display.update()
pygame.quit()