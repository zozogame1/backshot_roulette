# -*- coding: utf-8 -*-


# ========= IMPORTS =========

import pygame
import os


# ========= CLASSES =========

class Rectangle:
    def __init__(self, x, y, w, h, couleur=(255, 0, 0)):
        self.rect = pygame.Rect(x, y, w, h)
        self.couleur = couleur

    def dessine(self, surf):
        pygame.draw.rect(surf, self.couleur, self.rect)

class ImageBouton:
    def __init__(self, nom, ext, pos, size):
        chemin = os.path.join("Image", f"{nom}.{ext}")
        self.image = pygame.image.load(chemin).convert_alpha()
        self.image = pygame.transform.scale(self.image, size)
        self.rect = self.image.get_rect(topleft=pos)
        self.visible = False

    def dessine(self, surf):
        if self.visible:
            surf.blit(self.image, self.rect.topleft)

    def clique(self, pos):
        return self.visible and self.rect.collidepoint(pos)


# ========= FONCTIONS =========

def remplir(L, posX):
    for i in range(4):
        L.append(Rectangle(posX, 300, 20, 20))
        L.append(Rectangle(posX, 340, 20, 20))
        posX += 40


# ========= VARIABLES =========

pygame.init()
surf = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

run = True

objet = []
remplir(objet, 200)
r_clic = None

img1 = ImageBouton(
    nom="bouton",
    ext="jpg",
    pos=(100, 200),
    size=(120, 60)
)

img2 = ImageBouton(
    nom="bouton",
    ext="jpg",
    pos=(300, 200),
    size=(60, 60)
)


# ========= CORPS DE PROGRAMME =========

while run:
    surf.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            for r in objet:
                if r.rect.collidepoint(event.pos):
                    img1.visible = True
                    img2.visible = True
                    r_clic = r

                if img1.clique(event.pos) and r_clic:
                    print("ok")
                    objet.remove(r_clic)
                    img1.visible = False
                    img2.visible = False
                    
                if img2.clique(event.pos):
                    img1.visible = False
                    img2.visible = False

    if len(objet) == 0:
        remplir(objet, 200)

    for r in objet:
        r.dessine(surf)

    img1.dessine(surf)
    img2.dessine(surf)

    pygame.display.flip()
    clock.tick(60)
    
pygame.quit()
