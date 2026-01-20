# -*- coding: utf-8 -*-


# ========= IMPORTS =========

import pygame
import random
import os


# ========= CLASSES =========

class Player:
    
    def __init__(self, vie=3, items=[], cash=10, nbr_balles_tirees=0):
        self.v = vie
        self.i = items
        self.c = cash
        self.nbt = nbr_balles_tirees
    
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


# ========= VARIABLES =========

items_possibles = ["cigarette", "loupe", "scie", "bière"]

r1 = tir_control()
j1 = Player()
ordre_balles = r1.ordre_balles()
duree_round = r1.b

vivant = True
surf = pygame.display.set_mode((192,108))
clock=pygame.time.Clock()


# ========= FONCTIONS =========

def game_control():
    print(ordre_balles)
    r = 1
    if duree_round == len(ordre_balles):
        r = 2
    for i in range(r):
        j1.nouv_item()
    print(j1.i)
    item = str(input("Quel item utiliser ? "))
    y = item_possédé(item)
    print(y)
    n = 1
    if y == "scie utilisée":
        n = 2
    choix_tir = int(input("Tapez 1 pour vous tirer dessus, 2 pour tirer en face : "))
    for i in range(n):
        k = tir(choix_tir)
        print(r1.bd)
        j1.c = int(j1.nbt * 1 + (j1.c * (1 + 0.01)**(j1.nbt+1)))
        print(j1.c)
        j1.nbt += 1
        if k == "perdu":
            print("VIE EST DE :", j1.v)
            if j1.v == -1:
                print("FIN")
                return "FIN"

def tir(choix_tir):
    if choix_tir == 1:
        if ordre_balles[0] == 1:
            j1.v -= 1
            del ordre_balles[0]
            return "perdu"
        else:
            r1.retirer_balles(0, 1)
            del ordre_balles[0]
        return "vivant"
    elif choix_tir == 2 and r1.bd > 0:
        if ordre_balles[0] == 1:
            r1.retirer_balles(1, 0)
            r1.bd -= 1
        else:
            r1.retirer_balles(0, 1)
            r1.bd -= 1
        del ordre_balles[0]
        return "vivant"
    else:
        choix_tir = int(input("Il faut refaire"))
        tir(choix_tir)
    
def utiliser_item(item):
    if item == "cigarette":
        if j1.v < 3 and j1.v > -1:
            j1.v += 1
        j1.retirer_item(item)
        return "vie actualisée"
    if item == "loupe":
        x = "blanc"
        if ordre_balles[0] == 1:
            j1.retirer_item(item)
            x = "vraie"
        j1.retirer_item(item)
        return x
    if item == "scie":
        j1.retirer_item(item)
        return "scie utilisée"
    if item == "bière":
        x = r1.bb
        if ordre_balles[0] == 1:
            x = r1.vb
        del ordre_balles[0]
        x -= 1
        r1.b -= 1
        j1.retirer_item(item)
        print(ordre_balles)
        return "balle retirée"

def item_possédé(item):
    y = None
    for i in range(len(j1.i)):
        if j1.i[i] == item:
            y = utiliser_item(item)
            return y
    return y

def image(nom, ext, x=800, y=600):
    img = pygame.image.load(os.path.join("Image", f"{nom}.{ext}")).convert_alpha()
    img = pygame.transform.scale(img, (x, y))
    return img

def animation(nb_frames, nom, x=800, y=600):
    frames = []
    for i in range(1, nb_frames+1):
        img = pygame.image.load(os.path.join("Image", nom, f"{i}.jpg")).convert_alpha()
        img = pygame.transform.scale(img, (x, y))
        frames.append(img)
    return frames


# ========= CORPS DE PROGRAMME =========

while vivant :
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    clock.tick(60)
    surf.fill((0,0,0))
    x = game_control() #crash car plein d'appelle en boucle, 60 par secondes. Il faudrait separer les inputs de la fonction pour commencer (et ce qui peut aussi se répéter en boucle) : 20/01/26, 22:47 Mathis G-B
    if x == "FIN":
        vivant = False
pygame.quit()
