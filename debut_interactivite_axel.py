# -*- coding: utf-8 -*-
"""
Created on Wed Jan 21 17:05:30 2026

@author: loimic
"""
import pygame
pygame.init()

surf = pygame.display.set_mode((800,600))
run = True

class Rectangle:
    def __init__(self, x, y, w, h, couleur=(255,0,0)):
        self.rect = pygame.Rect(x, y, w, h)
        self.couleur = couleur

    def dessine(self, surf):
        pygame.draw.rect(surf, self.couleur, self.rect)

L = []
posX = 200
def remplir(L,posX):
    for i in range(4):
        L.append(Rectangle(posX, 300, 20, 20))
        L.append(Rectangle(posX, 340, 20, 20))
        posX += 40
remplir(L, posX)
while run:
    surf.fill((0,0,0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            for r in L:
                if r.rect.collidepoint(event.pos):
                    rep = str(input("voulez vous prendre cet objet : "))
                    if rep == "oui":
                        L.remove(r)
        if L == []:
            remplir(L,posX)
                    
    

    for carre in L:
        carre.dessine(surf)

    pygame.display.flip()

pygame.quit()

