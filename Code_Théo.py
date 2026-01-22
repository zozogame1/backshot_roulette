# -*- coding: utf-8 -*-


# ========= IMPORTS =========

import pygame
import random
import os


# ========= CLASSES =========

class Player:
    
    def __init__(self, vie=3, items=[], cash=15, nbr_balles_tirees=0):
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


# ========= VARIABLES =========

items_possibles = ["cigarette", "loupe", "scie", "bière"]

p = Player()
t = tir_control()
ordre_balles = t.ordre_balles()

vivant = True
round_continue = True
surf = pygame.display.set_mode((192,108))
clock=pygame.time.Clock()


# ========= FONCTIONS =========

def round_control(p, t):
    print(ordre_balles)
    n = 5
    if p.c > 20:
        n = 8
    m = random.randint(1, n)
    if m == 1:
        p.nouv_item()
    print(p.i)
    item = str(input("Quel item utiliser ? "))
    y = item_possédé(p, t, item)
    print(y)
    n = 1
    if y == "scie utilisée":
        n = 2
    choix_tir = int(input("Tapez 1 pour vous tirer dessus, 2 pour tirer en face : "))
    for i in range(n):
        k = tir(p, t, choix_tir)
        print("Tu peux encore tirer", t.bd, "fois devant toi")
        p.c = int(p.nbt * 1 + (p.c * (1 + 0.01)**(p.nbt+1)))
        print("Tu dispose de", p.c, "$")
        p.nbt += 1
        if k == "perdu":
            print("VIE EST DE :", p.v)
            if p.v == -1:
                print("FIN")
                return "FIN"
        elif k == "Le round est finit":
            return("FIN")

def tir(p, t, choix_tir):
    if len(ordre_balles) != 0:
        if choix_tir == 1:
            if ordre_balles[0] == 1:
                p.v -= 1
                del ordre_balles[0]
                return "perdu"
            else:
                t.retirer_balles(0, 1)
                del ordre_balles[0]
            return "vivant"
        elif choix_tir == 2 and t.bd > 0:
            if ordre_balles[0] == 1:
                t.retirer_balles(1, 0)
                t.bd -= 1
            else:
                t.retirer_balles(0, 1)
                t.bd -= 1
            del ordre_balles[0]
            return "vivant"
        else:
            choix_tir = int(input("Il faut refaire"))
            tir(choix_tir)
    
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

while vivant:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            vivant = False
    clock.tick(60)
    surf.fill((0,0,0))
    while round_continue:
        x = round_control(p, t) #crash car plein d'appelle en boucle, 60 par secondes. Il faudrait separer les inputs de la fonction pour commencer (et ce qui peut aussi se répéter en boucle) : 20/01/26, 22:47 Mathis G-B
        if x == "FIN":
            p.c = p.c//4
            round_continue = False
            print("Retour au lobby 1")
        elif len(ordre_balles) == 0 and p.v != -1:
            rejouer = str(input("Voulez-vous rejouer ?"))
            if rejouer == "oui":
                print("round suivant")
                if p.c < 15:
                    p.c = 15
                x = True
                p = Player(3, [], p.c, p.nbt)
                t = tir_control()
                ordre_balles = t.ordre_balles()
                duree_round = t.b
            else:
                round_continue = False
                print("Retour au lobby 2")
pygame.quit()
