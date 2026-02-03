#<<<<<<<< HEAD:Script_interactivité.py
# -*- coding: utf-8 -*-

# ========= IMPORTS =========

import pygame
import random
import os


# ========= CLASSES =========

class ImageBouton:
    def __init__(self, nom, ext, pos, size):
        self.item = nom
        chemin = os.path.join("images", f"{nom}.{ext}")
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
        self.bd = self.vb # balles à tirer devant restantes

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
    def retirer_balles(self, nbr_tirs_vb, nbr_tirs_bb):
        self.b -= nbr_tirs_vb + nbr_tirs_bb
        self.vb -= nbr_tirs_vb
        self.bb -= nbr_tirs_bb
        return self.b, self.vb, self.bb

# ========= FONCTIONS =========

def tir(p, t, choix_tir):
    if len(ordre_balles) != 0:
        
        if choix_tir == 1:
            if ordre_balles[0] == 1:
                p.v -= 1
                del ordre_balles[0]
            else:
                t.retirer_balles(0, 1)
                del ordre_balles[0]
        
        elif choix_tir == 2 and t.bd > 0:
            if ordre_balles[0] == 1:
                t.retirer_balles(1, 0)
                t.bd -= 1
            else:
                t.retirer_balles(0, 1)
                t.bd -= 1
            del ordre_balles[0]

def afficher_items(objet, inventaire, posX=430, posY=570, size=(250, 250)):
    objet.clear()
    
    items_par_ligne = (len(inventaire) + 1) // 2
    espace_x = size[0] + 30
    espace_y = size[1] + 10

    for i, item in enumerate(inventaire):
        ligne = i // items_par_ligne
        colonne = i % items_par_ligne

        x = posX + colonne * espace_x
        y = posY + ligne * espace_y

        bouton = ImageBouton(item, "png", (x, y), size)
        objet.append(bouton)

def utiliser_item(p, t, item):
    if item == "cigarette":
        if p.v < 3 and p.v > -1:
            p.v += 1
            return "cigarette_item"
        
    elif item == "loupe":
        if ordre_balles[0] == 1:
            return "loupe_item_vraie"
        return "loupe_item_blanc"

    elif item == "couteau":
        return "couteau_item"

    elif item == "biere":
        ordre_balles.pop(0)
        return "biere_item"

def image(nom, ext, x=1920, y=1080):
    img = pygame.image.load(os.path.join("images", f"{nom}.{ext}")).convert_alpha()
    img = pygame.transform.scale(img, (x, y))
    return img

def animation(nb_frames, nom, x=1920, y=1080):
    frames = []
    for i in range(1, nb_frames+1):
        img = pygame.image.load(os.path.join("images", nom, f"{i}.png")).convert_alpha()
        img = pygame.transform.scale(img, (x, y))
        frames.append(img)
    return frames


# ========= VARIABLES =========

pygame.init()
screen = pygame.display.set_mode((1920, 1080))
clock = pygame.time.Clock()
run = True

items_possibles = ["cigarette", "loupe", "couteau", "biere"]

p = Player(items=["couteau", "biere", "loupe", "loupe", "couteau", "biere", "loupe", "biere"])
t = tir_control()
ordre_balles = t.ordre_balles()
print(ordre_balles)

image_objet = []
afficher_items(image_objet, p.i)

img1 = ImageBouton("bouton", "png", (760, 500), (300, 100)) # accepter l'utilisation
img2 = ImageBouton("bouton", "png", (1075, 500), (100, 100)) # refuser l'utilisation
img3 = ImageBouton("bouton", "png", (760, 450), (400, 150)) # équivalent d'un bouton "jouer"
img4 = ImageBouton("bouton", "png", (710, 400), (500, 200)) # bouton inspecter
img5 = ImageBouton("check", "png", (1600, 600), (100, 100)) # bouton pour le tir
img6 = ImageBouton("bouton", "png", (1480, 500), (100, 100)) # tir sur soi
img7 = ImageBouton("bouton", "png", (1720, 500), (100, 100)) # tir en face

img1.visible = False
img2.visible = False
img3.visible = True
img4.visible = False
img6.visible = False
img7.visible = False

BG = image("BG", "png") # background
revolver = image("revolver0", "png", 300, 300) # pistolet
vie = image("bouton", "png", 125, 125) # vie
argent = image("bouton", "png", 270, 125) # argent
balles = image("bouton", "png", 75, 75) # balles à tirer en face restantes
img_item = image("bouton", "png", 400, 200) # texte utilisation items

obj = None
choix_tir = None
round_continue = False
pistoletX, pistoletY = 1500, 700
clicks = []
bouton_click = False
objet_utilisable = True


# ========= BOUCLE PRINCIPALE =========

while run:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            for i in range(len(image_objet)):
                if image_objet[i].clique(event.pos) and round_continue == True and objet_utilisable == True:
                    obj = image_objet[i]
                    img1.visible = True
                    img2.visible = True

            if img1.clique(event.pos):
                if p.c >= 10:
                    x = utiliser_item(p, t, obj.item)
                    p.retirer_item(obj.item)
                    p.c -= 10
                    img_item = image(x, "png", 100, 100)
                    objet_utilisable = False
                afficher_items(image_objet, p.i)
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
                
            if img5.clique(event.pos) and round_continue == True:
                img5.visible = False
                img6.visible = True
                img7.visible = True
                
            if img6.clique(event.pos):
                revolver = image("revolver1", "png", 300, 300)
                img_item = image("bouton", "png", 100, 100)
                choix_tir = 1
                pistoletX, pistoletY = 810, 500
                tir(p, t, choix_tir)
                p.c += 5
                objet_utilisable = True
            
            if img7.clique(event.pos):
                revolver = image("revolver2", "png", 300, 300)
                img_item = image("bouton", "png", 100, 100)
                choix_tir = 2
                pistoletX, pistoletY = 810, 500
                tir(p, t, choix_tir)
                p.c += 5
                objet_utilisable = True
            
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
            for i in range(len(image_objet)):
                if image_objet[i].clique(event.pos) and round_continue == True:
                    img4.visible = True
        
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 3:
            for i in range(len(image_objet)):
                if round_continue == True:
                    img4.visible = False
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                run = False
                
            elif event.key == pygame.K_a:
                bouton_click = True
                clicks.append("A")
                
            elif event.key == pygame.K_b:
                if clicks and clicks[-1] == "A":
                    revolver = image("revolver1", "png", 1720, 500)
                    bouton_click = False
                    print("bouton b pressé après a")
                elif clicks and clicks[-1]=="C":
                    revolver = image("revolver1", "png", 1720, 500)
                    bouton_click = False
                    print("bouton b pressé après un clic")
                else:
                    print("bouton b pressé mais pas de clicks avant")
                    
            elif event.key == pygame.K_d:
                if clicks and clicks[-1] == "A":
                    revolver = image("revolver2", "png", 1720, 500)
                    bouton_click = False
                    print("bouton b pressé après a")
                elif clicks and clicks[-1]=="C":
                    revolver = image("revolver2", "png", 1720, 500)
                    bouton_click = False
                    print("bouton b pressé après un clic")
                else:
                    print("bouton b pressé mais pas de clicks avant")

    screen.blit(BG, (0, 0))
    screen.blit(revolver, (pistoletX, pistoletY))
    screen.blit(argent, (1600, 50))
    screen.blit(img_item, (800, 200))
                    
    for i in range(len(image_objet)):
        image_objet[i].dessine(screen)
    
    petite_moitie_bd = t.bd // 2
    grosse_moitie_bd = t.bd - petite_moitie_bd
    
    for i in range(petite_moitie_bd):
        posX = 1700
        posY = 200
        posY = posY + i*85
        screen.blit(balles, (posX, posY))
        
    for i in range(grosse_moitie_bd):
        posX = 1785
        posY = 200
        posY = posY + i*85
        screen.blit(balles, (posX, posY))
        
    for i in range(p.v):
        posX = 50
        posX = posX + i*130
        screen.blit(vie, (posX, 50))

    img1.dessine(screen)
    img2.dessine(screen)
    img3.dessine(screen)
    img4.dessine(screen)
    img5.dessine(screen)
    img6.dessine(screen)
    img7.dessine(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
#========
# -*- coding: utf-8 -*-

# ========= IMPORTS =========

import pygame
import random
import os


# ========= CLASSES =========

class ImageBouton:
    def __init__(self, nom, ext, pos, size):
        self.item = nom
        chemin = os.path.join("images", f"{nom}.{ext}")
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
    def retirer_balles(self, nbr_tirs_vb, nbr_tirs_bb):
        self.b -= nbr_tirs_vb + nbr_tirs_bb
        self.vb -= nbr_tirs_vb
        self.bb -= nbr_tirs_bb
        return self.b, self.vb, self.bb

# ========= FONCTIONS =========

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
        
        elif choix_tir == 2:
            if ordre_balles[0] == 1:
                t.retirer_balles(1, 0)
            else:
                t.retirer_balles(0, 1)
            del ordre_balles[0]
            return "vivant"
        # else:
        #     choix_tir = int(input("Il faut refaire"))
        #     tir(choix_tir)

def afficher_items(objet, inventaire, posX=430, posY=570, size=(250, 250)):
    objet.clear()
    
    items_par_ligne = (len(inventaire) + 1) // 2
    espace_x = size[0] + 30
    espace_y = size[1] + 10

    for i, item in enumerate(inventaire):
        ligne = i // items_par_ligne
        colonne = i % items_par_ligne

        x = posX + colonne * espace_x
        y = posY + ligne * espace_y

        bouton = ImageBouton(item, "png", (x, y), size)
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

def image(nom, ext, x=1920, y=1080):
    img = pygame.image.load(os.path.join("images", f"{nom}.{ext}")).convert_alpha()
    img = pygame.transform.scale(img, (x, y))
    return img

def animation(nb_frames, nom, x=1920, y=1080):
    frames = []
    for i in range(1, nb_frames+1):
        img = pygame.image.load(os.path.join("images", nom, f"{i}.png")).convert_alpha()
        img = pygame.transform.scale(img, (x, y))
        frames.append(img)
    return frames


# ========= VARIABLES =========

pygame.init()
screen = pygame.display.set_mode((1920, 1080))
clock = pygame.time.Clock()
run = True

items_possibles = ["cigarette", "loupe", "scie", "biere"]

p = Player(items=["loupe", "biere", "loupe", "loupe", "biere", "biere", "loupe", "biere"])
t = tir_control()
ordre_balles = t.ordre_balles()

image_objet = []
afficher_items(image_objet, p.i)

img1 = ImageBouton("bouton", "png", (760, 500), (300, 100)) # accepter l'utilisation
img2 = ImageBouton("bouton", "png", (1075, 500), (100, 100)) # refuser l'utilisation
img3 = ImageBouton("bouton", "png", (760, 450), (400, 150)) # équivalent d'un bouton "jouer"
img4 = ImageBouton("bouton", "png", (710, 400), (500, 200)) # bouton inspecter
img5 = ImageBouton("check", "png", (1600, 600), (100, 100)) # bouton pour le tir
img6 = ImageBouton("bouton", "png", (1480, 500), (100, 100)) # tir sur soi
img7 = ImageBouton("bouton", "png", (1720, 500), (100, 100)) # tir en face
img8 = image("revolver0", "png", 300, 300) # pistolet

img1.visible = False
img2.visible = False
img3.visible = True
img4.visible = False
img6.visible = False
img7.visible = False

BG = image("BG", "png")

obj = None
choix_tir = None
round_continue = False
pistoletX, pistoletY = 1500, 700

clicks = []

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

            if img1.clique(event.pos):
                x = utiliser_item(p, t, obj.item)
                afficher_items(image_objet, p.i)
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
                
            if img5.clique(event.pos) and round_continue == True:
                img5.visible = False
                img6.visible = True
                img7.visible = True
                
            if img6.clique(event.pos):
                img8 = image("revolver1", "png", 300, 300)
                choix_tir = 1
                pistoletX, pistoletY = 810, 500
                tir(p, t, choix_tir)
            
            if img7.clique(event.pos):
                img8 = image("revolver2", "png", 300, 300)
                choix_tir = 2
                pistoletX, pistoletY = 810, 500
                tir(p, t, choix_tir)
            
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
            for i in range(len(image_objet)):
                if image_objet[i].clique(event.pos) and round_continue == True:
                    img4.visible = True
        
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 3:
            for i in range(len(image_objet)):
                if round_continue == True:
                    img4.visible = False
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                run = False
            elif event.key == pygame.K_a:
                img5.visible = False
                img6.visible = True
                img7.visible = True
                clicks.append("A")
            elif event.key == pygame.K_b:
                if clicks and clicks[-1] == "A":
                    img8 = image("revolver1", "png", 1720, 500)
                    img5.visible = True
                    img6.visible = False
                    img7.visible = False
                    print("bouton b pressé après a")
                elif clicks and clicks[-1]=="C":
                    img8 = image("revolver1", "png", 1720, 500)
                    img5.visible = True
                    img6.visible = False
                    img7.visible = False
                    print("bouton b pressé après un clic")
                else:
                    print("bouton b pressé mais pas de clicks avant")
            elif event.key == pygame.K_d:
                if clicks and clicks[-1] == "A":
                    img8 = image("revolver2", "png", 1720, 500)
                    img5.visible = True
                    img6.visible = False
                    img7.visible = False
                    print("bouton b pressé après a")
                elif clicks and clicks[-1]=="C":
                    img8 = image("revolver2", "png", 1720, 500)
                    img5.visible = True
                    img6.visible = False
                    img7.visible = False
                    print("bouton b pressé après un clic")
                else:
                    print("bouton b pressé mais pas de clicks avant")

                
    screen.blit(BG, (0, 0))
    screen.blit(img8, (pistoletX, pistoletY))       
                    
    for i in range(len(image_objet)):
        image_objet[i].dessine(screen)

    img1.dessine(screen)
    img2.dessine(screen)
    img3.dessine(screen)
    img4.dessine(screen)
    img5.dessine(screen)
    img6.dessine(screen)
    img7.dessine(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
#>>>>>>>> 4617abd9dbb484612a2dd13608375b9c9005aec2:Code_interactivité_Théo (2).py
