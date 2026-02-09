
# -*- coding: utf-8 -*-

# ========= IMPORTS + INITIALISATIONS =========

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

def tir(choix_tir):
    if len(ordre_balles) != 0:
        
        if choix_tir == 1:
            if ordre_balles[0] == 1:
                p.v -= 1
                t.retirer_balles(1, 0)
                son_mort.play()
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
        
        son_du_tir.play()
        p.c += 5

def afficher_items(objet, inventaire, posX=430, posY=570, size=(250, 250)):
    objet.clear()
    
    items_par_ligne = (len(inventaire) + 1) // 2
    espace_x = size[0] + 30
    espace_y = size[1] + 30

    for i, item in enumerate(inventaire):
        ligne = i // items_par_ligne
        colonne = i % items_par_ligne

        x = posX + colonne * espace_x
        y = posY + ligne * espace_y

        bouton = ImageBouton(item, "png", (x, y), size)
        objet.append(bouton)

def utiliser_item(item):
    if item == "cigarette":
        if p.v < 3 and p.v > -1:
            p.v += 1
            return "cigarette_item_oui"
        return "cigarette_item_non"
        
    elif item == "loupe":
        if ordre_balles[0] == 1:
            return "loupe_item_vraie"
        return "loupe_item_blanc"

    elif item == "couteau":
        return "couteau_item"

    elif item == "biere":
        ordre_balles.pop(0)
        t.b -= 1
        return "biere_item"

def ajouter_item():
    if len(p.i) < 8:
        p.nouv_item()

def image(nom, ext, x=1920, y=1080):
    img = pygame.image.load(os.path.join("images", f"{nom}.{ext}")).convert_alpha()
    img = pygame.transform.scale(img, (x, y))
    return img


# ========= VARIABLES =========

pygame.init()
pygame.font.init()
pygame.mixer.init()
screen = pygame.display.set_mode((1920, 1080))
clock = pygame.time.Clock()
run = True

items_possibles = ["cigarette", "loupe", "couteau", "biere"]

p = Player(items=[])
t = tir_control()
ordre_balles = t.ordre_balles()
print(ordre_balles)

image_objet = []
afficher_items(image_objet, p.i)

img1 = ImageBouton("item_oui", "png", (800, 150), (100, 100)) # accepter l'utilisation
img2 = ImageBouton("item_non", "png", (1000, 150), (100, 100)) # refuser l'utilisation
img3 = ImageBouton("bouton", "png", (760, 450), (400, 150)) # équivalent d'un bouton "jouer"
img4 = ImageBouton("bouton", "png", (710, 400), (500, 200)) # bouton inspecter
<<<<<<< HEAD
img5 = ImageBouton("shoot", "png", (1600, 600), (200, 200)) # bouton pour le tir
=======
img5 = ImageBouton("shoot", "png", (1650, 775), (225, 225)) # bouton pour le tir
>>>>>>> d74f19e1a732fb7aa75507cff252fc60ecd4e081
img6 = ImageBouton("bouton", "png", (1480, 500), (100, 100)) # tir sur soi
img7 = ImageBouton("bouton", "png", (1720, 500), (100, 100)) # tir en face
img8 = ImageBouton("bouton", "png", (760, 250), (400, 150)) # équivalent d'un bouton rejouer

img1.visible = False
img2.visible = False
img3.visible = True
img4.visible = False
img5.visible = False
img6.visible = False
img7.visible = False
img8.visible = False

BG = image("bg_2", "png") # background
revolver = image("revolver0", "png", 300, 300) # pistolet
vie = image("Vie", "png", 125, 125) # vie
argent = image("argent_bg", "png", 270, 125) # argent
balles = image("balles", "png", 75, 75) # balles à tirer en face restantes
img_item = image("bouton", "png", 550, 150) # texte utilisation items
pendule = image("pendule " + str(t.b), "png", 300, 300) # pendule du nombre de balles
noir_bg = image("noir", "png", 1920, 1080)

obj = None
choix_tir = None
round_continue = False
pistoletX, pistoletY = 830, 700
clicks = []
bouton_click = False
text_font = pygame.font.SysFont("Arial", 30, bold=True, italic = True)

objet_utilisable = True
couteau_utilise = False

# SON
son_du_tir = pygame.mixer.Sound("sons/sound_effects/tir_revolver.mp3")
son_mort = pygame.mixer.Sound("sons/sound_effects/scream.mp3")
pygame.mixer.music.load("sons/musiques/main.mp3")
pygame.mixer.music.play(-1)

# TEXTE
font = pygame.font.SysFont("VT323", 50)
<<<<<<< HEAD
text = font.render("Game Over", True, (255,255,255))

=======
alpha = 255
direction = 0
>>>>>>> d74f19e1a732fb7aa75507cff252fc60ecd4e081

# ========= BOUCLE PRINCIPALE =========

while run:
    screen.fill((255, 255, 255))
    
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
                    x = utiliser_item(obj.item)
                    if x != "cigarette_item_non":
                        p.retirer_item(obj.item)
                    if obj.item == "couteau":
                        couteau_utilise = True
                    p.c -= 10
                    img_item = image(x, "png", 625, 225)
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
                direction = -4
                img3.visible = False
                img5.visible = True
                round_continue = True
                
            if img5.clique(event.pos) and round_continue == True:
                bouton_click = True
                clicks.append("C")
                
            if img6.clique(event.pos):
                revolver = image("revolver1", "png", 300, 300)
                img_item = image("bouton", "png", 550, 150)
                choix_tir = 1
                pistoletX, pistoletY = 810, 350
                if couteau_utilise == True:
                    for i in range(2):
<<<<<<< HEAD
                        tir(p, t, choix_tir)
                        son_du_tir.play()
                        p.c += 5
                        p.nouv_item()
                else:
                    tir(p, t, choix_tir)
                    p.c += 5
                    p.nouv_item()
=======
                        tir(choix_tir)
                        ajouter_item()
                else:
                    tir(choix_tir)
                    ajouter_item()
>>>>>>> d74f19e1a732fb7aa75507cff252fc60ecd4e081
                objet_utilisable = True
                couteau_utilise = False
                bouton_click = False
                
            if img7.clique(event.pos):
                revolver = image("revolver2", "png", 300, 300)
                img_item = image("bouton", "png", 550, 150)
                choix_tir = 2
                pistoletX, pistoletY = 810, 350
                if couteau_utilise == True:
                    for i in range(2):
<<<<<<< HEAD
                        tir(p, t, choix_tir)
                        son_du_tir.play()
                        p.c += 5
                        p.nouv_item()
                else:
                    tir(p, t, choix_tir)
                    p.c += 5
                    p.nouv_item()
=======
                        tir(choix_tir)
                        ajouter_item()
                else:
                    tir(choix_tir)
                    ajouter_item()
>>>>>>> d74f19e1a732fb7aa75507cff252fc60ecd4e081
                objet_utilisable = True
                bouton_click = False
                son_du_tir.play()
            
            if img8.clique(event.pos) and round_continue == False:
                if p.v == 0:
                    p.c = int(p.c//(1/4))
                img8.visible = False
                round_continue = True
                
                p = Player(items=[], cash=p.c)
                t = tir_control()
                ordre_balles = t.ordre_balles()
                revolver = image("revolver0", "png", 300, 300)
                print(ordre_balles)

                image_objet = []
                afficher_items(image_objet, p.i)
                
                obj = None
                choix_tir = None
                pistoletX, pistoletY = 830, 700
                clicks = []
                bouton_click = False
                direction = -4

                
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
                if clicks and clicks[-1] == "A" and round_continue == True:
                    revolver = image("revolver1", "png", 300, 300)
                    img_item = image("bouton", "png", 550, 150)
                    choix_tir = 1
                    pistoletX, pistoletY = 810, 350
                    if couteau_utilise == True:
                        for i in range(2):
<<<<<<< HEAD
                            tir(p, t, choix_tir)
                            p.c += 5
                            p.nouv_item()
                    else:
                        tir(p, t, choix_tir)
                        p.c += 5
                        p.nouv_item()
=======
                            tir(choix_tir)
                            ajouter_item()
                    else:
                        tir(choix_tir)
                        ajouter_item()
>>>>>>> d74f19e1a732fb7aa75507cff252fc60ecd4e081
                    objet_utilisable = True
                    couteau_utilise = False
                    son_du_tir.play()
                    bouton_click = False
                    clicks.append("B")
                    
                elif clicks and clicks[-1]=="C" and round_continue == True:
                    revolver = image("revolver1", "png", 300, 300)
                    img_item = image("bouton", "png", 550, 150)
                    choix_tir = 1
                    pistoletX, pistoletY = 810, 350
                    if couteau_utilise == True:
                        for i in range(2):
<<<<<<< HEAD
                            tir(p, t, choix_tir)
                            p.c += 5
                            p.nouv_item()
                    else:
                        tir(p, t, choix_tir)
                        p.c += 5
                        p.nouv_item()
=======
                            tir(choix_tir)
                            ajouter_item()
                    else:
                        tir(choix_tir)
                        ajouter_item()
>>>>>>> d74f19e1a732fb7aa75507cff252fc60ecd4e081
                    objet_utilisable = True
                    couteau_utilise = False
                    son_du_tir.play()
                    bouton_click = False
                    clicks.append("B")
                    
            elif event.key == pygame.K_d:
                if clicks and clicks[-1] == "A" and round_continue == True:
                    revolver = image("revolver2", "png", 300, 300)
                    img_item = image("bouton", "png", 550, 150)
                    choix_tir = 2
                    pistoletX, pistoletY = 810, 350
                    if couteau_utilise == True:
                        for i in range(2):
<<<<<<< HEAD
                            tir(p, t, choix_tir)
                            p.c += 5
                            p.nouv_item()
                    else:
                        tir(p, t, choix_tir)
                        p.c += 5
                        p.nouv_item()
=======
                            tir(choix_tir)
                            ajouter_item()
                    else:
                        tir(choix_tir)
                        ajouter_item()
>>>>>>> d74f19e1a732fb7aa75507cff252fc60ecd4e081
                    objet_utilisable = True
                    son_du_tir.play() 
                    bouton_click = False
                    clicks.append("D")
                    
                elif clicks and clicks[-1]=="C" and round_continue == True:
                    revolver = image("revolver2", "png", 300, 300)
                    iimg_item = image("bouton", "png", 550, 150)
                    choix_tir = 2
                    pistoletX, pistoletY = 810, 350
                    if couteau_utilise == True:
                        for i in range(2):
<<<<<<< HEAD
                            tir(p, t, choix_tir)
                            p.c += 5
                            p.nouv_item()
                    else:
                        tir(p, t, choix_tir)
                        p.c += 5
                        p.nouv_item()
=======
                            tir(choix_tir)
                            ajouter_item()
                    else:
                        tir(choix_tir)
                        ajouter_item()
>>>>>>> d74f19e1a732fb7aa75507cff252fc60ecd4e081
                    objet_utilisable = True
                    son_du_tir.play() 
                    bouton_click = False
                    clicks.append("D")
    
    afficher_items(image_objet, p.i)
    
    if bouton_click == True:
        img5.visible = False
        img6.visible = True
<<<<<<< HEAD
        img7.visible = True
    elif bouton_click == False:
        img5.visible = True
        img6.visible = False
        img7.visible = False
    
    if p.v == 0 or len(ordre_balles) == 0:
=======
        if t.bd > 0:
            img7.visible = True
    elif bouton_click == False:
        if img3.visible == False:
            img5.visible = True
        img6.visible = False
        img7.visible = False
    
    if p.v == 0 or ordre_balles == []:
>>>>>>> d74f19e1a732fb7aa75507cff252fc60ecd4e081
        round_continue = False
        img1.visible = False
        img2.visible = False
        img3.visible = False
        img4.visible = False
        img5.visible = False
        img6.visible = False
        img7.visible = False
        img8.visible = True
<<<<<<< HEAD
        if p.v == 0:
            p.c = p.c//(1/4)
=======
>>>>>>> d74f19e1a732fb7aa75507cff252fc60ecd4e081
      
    screen.blit(BG, (0, 0))
    screen.blit(revolver, (pistoletX, pistoletY))
    screen.blit(argent, (1600, 50))
    screen.blit(img_item, (647, 30))
    
    cash = font.render(str(p.c), True, (0, 0, 0))
    screen.blit(cash, (1705, 95))
    
    pendule = image("pendule " + str(t.b), "png", 300, 300)
    screen.blit(pendule, (1200, 500))
                   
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
        
    if img8.visible:
        direction += 4
    
    if alpha < 0:
        alpha = 0
    elif alpha > 255:
        alpha = 255
        
    alpha += direction
    noir_bg.set_alpha(alpha)

    screen.blit(noir_bg, (0, 0))

    img1.dessine(screen)
    img2.dessine(screen)
    img3.dessine(screen)
    img4.dessine(screen)
    img5.dessine(screen)
    img6.dessine(screen)
    img7.dessine(screen)
    img8.dessine(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
