# -*- coding: utf-8 -*-


# ========= IMPORTS =========

import pygame
import random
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
        chemin = os.path.join("images", f"{nom}.{ext}")
        self.image = pygame.image.load(chemin).convert_alpha()
        self.image = pygame.transform.scale(self.image, size)
        self.rect = self.image.get_rect(topleft=pos)
        self.visible = False

    def dessine(self, surf):
        if self.visible:
            surf.blit(self.image, self.rect.topleft)

    def clique(self, pos):
        return self.visible and self.rect.collidepoint(pos)

class Player:
    
    def __init__(self, vie=3, items=[], cash=15, nbr_balles_tirees=0):
        self.v = vie
        self.i = items
        self.c = cash
    
    def nouv_item(self):
        x = random.randint(0, len(items_possibles)-1)
        return self.i.append(items_possibles[x])
    
    def retirer_item(self, a_retirer):
        x = self.i
        for i in range(len(x)):
            if x[i] == a_retirer:
                del x[i]
                return x
        return x

class tir_control:
    
    def __init__(self):
        self.b = random.randint(9, 12)
        self.vb = int(self.b * ((random.randrange(40, 80, 10))/100))
        if self.vb <= 3:
            self.vb = 4
        self.bb = self.b - self.vb
        self.bd = self.vb

    def ordre_balles(self):
        b = self.b
        vb = self.vb
        bb = self.bb
        x = []
        for i in range(b):
            y = random.randint(1, 2)
            if y == 1:
                if vb != 0:
                    vb -= 1
                    x.append(1)
                else:
                    bb -= 1
                    x.append(2)
            if y == 2:
                if bb != 0:
                    bb -= 1
                    x.append(2)
                else:
                    vb -= 1
                    x.append(1)
        return x
    
    def retirer_balles(self, nbr_tirs_vb, nbr_tirs_bb):
        self.b -= nbr_tirs_vb + nbr_tirs_bb
        self.vb -= nbr_tirs_vb
        self.bb -= nbr_tirs_bb
        return self.b, self.vb, self.bb


# ========= FONCTIONS =========

def remplir(L, posX):
    for i in range(4):
        L.append(Rectangle(posX, 300, 20, 20))
        L.append(Rectangle(posX, 340, 20, 20))
        posX += 40

def utiliser_item(p, t, item):
    if p.c >= 10:
        if item == "cigarette":
            if p.v < 3 and p.v > -1:
                p.v += 1
            p.retirer_item(item)
            p.c -= 10
            return "vie actualisée"
        if item == "loupe":
            x = "blanc"
            if ordre_balles[0] == 1:
                p.retirer_item(item)
                x = "vraie"
            p.retirer_item(item)
            p.c -= 10
            return x
        if item == "scie":
            p.retirer_item(item)
            p.c -= 10
            return "scie utilisée"
        if item == "bière":
            x = t.bb
            if ordre_balles[0] == 1:
                x = t.vb
            del ordre_balles[0]
            x -= 1
            t.b -= 1
            p.retirer_item(item)
            print(ordre_balles)
            p.c -= 10
            return "balle retirée"
    return "manque d'argent"

def item_possédé(p, t, item):
    y = None
    for i in range(len(p.i)):
        if p.i[i] == item:
            y = utiliser_item(p, t, item)
            return y
    return y


# ========= VARIABLES =========

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

run = True

objet = []
remplir(objet, 200)
r_clic = None

img1 = ImageBouton(
    nom="bouton",
    ext="png",
    pos=(100, 200),
    size=(120, 60)
)

img2 = ImageBouton(
    nom="bouton",
    ext="png",
    pos=(300, 200),
    size=(60, 60)
)

img3 = ImageBouton(
    nom="bouton",
    ext="png",
    pos=(500, 300),
    size=(120, 120)
)

items_possibles = ["cigarette", "loupe", "scie", "bière"]

p = Player()
t = tir_control()
ordre_balles = t.ordre_balles()

vivant = True
round_continue = False

img3.visible = True


# ========= CORPS DE PROGRAMME =========

while run:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if round_continue == True:
                for r in objet:
                    if r.rect.collidepoint(event.pos):
                        img1.visible = True
                        img2.visible = True
                        r_clic = r
                        print(r_clic)
    
                    if img1.clique(event.pos) and r_clic:
                        objet.remove(r_clic)
                        item_possédé(p, t, p.i[r_clic])
                        img1.visible = False
                        img2.visible = False
                        
                    if img2.clique(event.pos):
                        img1.visible = False
                        img2.visible = False
            if img3.clique(event.pos):
                img3.visible = False
    if len(objet) == 0:
        remplir(objet, 200)

    for r in objet:
        r.dessine(screen)

    img1.dessine(screen)
    img2.dessine(screen)
    img3.dessine(screen)

    pygame.display.flip()
    clock.tick(60)
    
pygame.quit()
