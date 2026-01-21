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
duree_round = t.b

vivant = True
round_continue = True
surf = pygame.display.set_mode((192,108))
clock=pygame.time.Clock()


# ========= FONCTIONS =========

def round_control(p, t):
    print(ordre_balles)
    r = 1
    if duree_round == len(ordre_balles):
        r = 2
    for i in range(r):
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
        print(t.bd)
        p.c = int(p.nbt * 1 + (p.c * (1 + 0.01)**(p.nbt+1)))
        print(p.c)
        p.nbt += 1
        if k == "perdu":
            print("VIE EST DE :", p.v)
            if p.v == -1:
                print("FIN")
                return "FIN"

def tir(p, t, choix_tir):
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
    if item == "cigarette":
        if p.v < 3 and p.v > -1:
            p.v += 1
        p.retirer_item(item)
        return "vie actualisée"
    if item == "loupe":
        x = "blanc"
        if ordre_balles[0] == 1:
            p.retirer_item(item)
            x = "vraie"
        p.retirer_item(item)
        return x
    if item == "scie":
        p.retirer_item(item)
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
        return "balle retirée"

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
        elif len(ordre_balles) == 0:
            rejouer = str(input("Voulez-vous rejouer ?"))
            if rejouer == "oui":
                print("round suivant")
                x = True
            else:
                round_continue = False
                print("Retour au lobby 2")
pygame.quit()

# -*- coding: utf-8 -*-

def max_et_indice(tab:list):
    m = tab[0]
    indice = 0
    for i in range(len(tab)):
        if tab[i] > m:
            m = tab[i]
            indice = i
    return (m, indice)

def est_un_ordre(tab):
    '''
    Renvoie True si tab est de longueur n et contient tous les
    entiers de 1 à n, False sinon
    '''
    n = len(tab)
    # les entiers vus lors du parcours
    vus = []
    for x in tab:
        if x < 1 or x > n or x in vus:
            return False
        vus.append(x)
    return True

def nombre_points_rupture(ordre):
    '''
    Renvoie le nombre de point de rupture de ordre qui représente
    un ordre de gènes de chromosome
    '''
    # on vérifie que ordre est un ordre de gènes
    assert est_un_ordre(ordre)
    n = len(ordre)
    nb = 0
    if ordre[0] != 1: # le premier n'est pas 1
        nb = nb + 1
    i = 0
    while i < n - 1:
        if (ordre[i+1] - ordre[i]) not in [-1, 1]: # l'écart n'est pas 1
            nb = nb + 1
        i = i + 1 
    if ordre[i] != n: # le dernier n'est pas n
        nb = nb + 1
    return nb

print(est_un_ordre([1, 6, 2, 8, 3, 7]))
print(est_un_ordre([5, 4, 3, 6, 7, 2, 1, 8, 9]))
print(nombre_points_rupture([5, 4, 3, 6, 7, 2, 1, 8, 9]))
print(nombre_points_rupture([1, 2, 3, 4, 5]))
print(nombre_points_rupture([1, 6, 2, 8, 3, 7, 4, 5]))
print(nombre_points_rupture([2, 1, 3, 4]))
