# -*- coding: utf-8 -*-

# ========= IMPORTS =========

import pygame
import random
import os


# ========= CLASSES =========

class ImageBouton:
    def __init__(self, nom, ext, pos, size):
        self.item = nom
        chemin = os.path.join("Image", f"{nom}.{ext}")
        self.image = pygame.image.load(chemin).convert_alpha()
        self.image = pygame.transform.scale(self.image, size)
        self.rect = self.image.get_rect(topleft=pos)
        self.visible = True

    def dessine(self, surf):
        if self.visible:
            surf.blit(self.image, self.rect.topleft)

    def clique(self, pos):
        return self.visible and self.rect.collidepoint(pos)

class Player:
    def __init__(self, vie=3, items=[], cash=150):
        self.v = vie
        self.i = items
        self.c = cash

    def nouv_item(self):
        self.i.append(random.choice(items_possibles))

    def retirer_item(self, item):
        if item in self.i:
            self.i.remove(item)

class tir_control:
    def __init__(self):
        self.b = random.randint(9, 12)
        self.vb = int(self.b * (random.randrange(40, 80, 10) / 100))
        if self.vb <= 3:
            self.vb = 4
        self.bb = self.b - self.vb

    def ordre_balles(self):
        x = []
        vb, bb = self.vb, self.bb
        for _ in range(self.b):
            if random.randint(1, 2) == 1 and vb > 0 or bb == 0:
                vb -= 1
                x.append(1)
            else:
                bb -= 1
                x.append(2)
        return x


# ========= FONCTIONS =========

def remplir(objet, inventaire, posX=250, posY=400, size=(60, 60)):
    objet.clear()
    
    items_par_ligne = (len(inventaire) + 1) // 2
    espace_x = size[0] + 20
    espace_y = size[1] + 20

    for i, item in enumerate(inventaire):
        ligne = i // items_par_ligne
        colonne = i % items_par_ligne

        x = posX + colonne * espace_x
        y = posY + ligne * espace_y

        bouton = ImageBouton(item, "jpg", (x, y), size)
        objet.append(bouton)

def utiliser_item(p, t, item):
    if p.c < 10:
        return "manque d'argent"

    if item == "cigarette":
        if p.v < 3:
            p.v += 1

    elif item == "loupe":
        pass

    elif item == "couteau":
        pass

    elif item == "biere":
        ordre_balles.pop(0)

    p.retirer_item(item)
    p.c -= 10


# ========= VARIABLES =========

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
run = True

items_possibles = ["cigarette", "loupe", "couteau", "biere"]

p = Player(items=["cigarette", "loupe", "biere", "cigarette", "loupe", "biere", "cigarette", "loupe"])
t = tir_control()
ordre_balles = t.ordre_balles()

image_objet = []
remplir(image_objet, p.i)

img1 = ImageBouton("bouton", "png", (300, 300), (120, 60))
img2 = ImageBouton("bouton", "png", (430, 300), (60, 60))
img3 = ImageBouton("bouton", "png", (290, 200), (220, 100))
img4 = ImageBouton("bouton", "png", (100, 200), (220, 100))

img1.visible = False
img2.visible = False
img3.visible = True
img4.visible = False

obj = None
round_continue = False

# ========= BOUCLE PRINCIPALE =========

while run:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:

            for i in range(len(image_objet)):
                if image_objet[i].clique(event.pos) and round_continue == True:
                    obj = image_objet[i]
                    img1.visible = True
                    img2.visible = True

            if img1.clique(event.pos) and obj != []:
                x = utiliser_item(p, t, obj.item)
                remplir(image_objet, p.i)
                img1.visible = False
                img2.visible = False
                obj = None
                if x == "manque d'argent":
                    img3.visible = True

            if img2.clique(event.pos):
                img1.visible = False
                img2.visible = False
                obj = None

            if img3.clique(event.pos):
                img3.visible = False
                round_continue = True       
        
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
            for i in range(len(image_objet)):
                if image_objet[i].clique(event.pos) and round_continue == True:
                    img4.visible = True
        
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 3:
            for i in range(len(image_objet)):
                if image_objet[i].clique(event.pos) and round_continue == True:
                    img4.visible = False
                    
    for r in image_objet:
        r.dessine(screen)

    img1.dessine(screen)
    img2.dessine(screen)
    img3.dessine(screen)
    img4.dessine(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
