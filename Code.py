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
    def __init__(self, vie=3, items=[], cash=10):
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
<<<<<<< HEAD

=======
            
>>>>>>> 4018894f98d9259ca0f34e34a92ce9891bbcf3b2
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
        p.c += 15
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
        x = random.randint(1, 2)
        if x == 1:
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

img1 = ImageBouton("item_oui", "png", (700, 50), (150, 150)) # accepter l'utilisation
img2 = ImageBouton("item_non", "png", (1085, 50), (150, 150)) # refuser l'utilisation
img3 = ImageBouton("bouton_jouer", "png", (760, 450), (400, 150)) # bouton "jouer"
img4 = ImageBouton("bouton", "png", (710, 400), (500, 200)) # bouton inspecter
img5 = ImageBouton("shoot", "png", (1650, 775), (225, 225)) # bouton pour le tir
img6 = ImageBouton("bouton", "png", (1480, 500), (100, 100)) # tir sur soi
img7 = ImageBouton("bouton", "png", (1720, 500), (100, 100)) # tir en face
img8 = ImageBouton("bouton_rejouer", "png", (760, 450), (400, 150)) # bouton rejouer
img9 = ImageBouton("bouton_shop", "png", (760, 650), (400, 150)) # bouton boutique
img10 = ImageBouton("bouton_credits", "png", (760, 850), (400, 150)) # bouton crédits
img11 = ImageBouton("boite", "png", (435, 20), (1050, 1050)) # fond boutique / crédits
img12 = ImageBouton("item_non", "png", (1400, 50), (100, 100)) # fermer fond boutique / crédits
img13 = ImageBouton("bouton", "png", (1000, 600), (200, 100)) # bouton achat skin

img_false = [img1, img2, img3, img4, img5, img6, img7, img11, img12, img13]
for i in range(len(img_false)):
    img_false[i].visible = False

skin_revolver = "revolver"

BG = image("BG", "png") # background
revolver = image(skin_revolver + "0", "png", 300, 300) # pistolet
vie = image("Vie", "png", 125, 125) # vie
argent = image("argent_bg", "png", 270, 125) # argent
balles = image("balles", "png", 75, 75) # balles à tirer en face restantes
img_item = image("bouton", "png", 0, 0) # texte utilisation items
pendule = image("pendule " + str(t.b), "png", 300, 300) # pendule du nombre de balles
noir_bg = image("noir", "png")

pistoletX, pistoletY = 830, 700

obj = None
choix_tir = None
round_continue = False
objet_utilisable = True
couteau_utilise = False
bouton_click = False
clicks = []
defaite_played = False
victoire_played = False

# SON
MUSIC_FOND = "sons/musiques/main.mp3"
VOLUME_FOND = 0.3
MUSIC_SHOP = "sons/musiques/Shop.mp3"
VOLUME_SHOP = 0.3
son_du_tir = pygame.mixer.Sound("sons/sound_effects/tir_revolver.mp3")
son_mort = pygame.mixer.Sound("sons/sound_effects/scream.mp3")
son_clique_menu = pygame.mixer.Sound("sons/sound_effects/clique_menu.mp3")
son_ne_pas_utiliser = pygame.mixer.Sound("sons/sound_effects/ne_pas_utiliser.mp3")  
son_utiliser = pygame.mixer.Sound("sons/sound_effects/utiliser.mp3")
son_victoire = pygame.mixer.Sound("sons/sound_effects/victoire.mp3")
son_defaite = pygame.mixer.Sound("sons/sound_effects/defaite.mp3")
son_fermer_shop = pygame.mixer.Sound("sons/sound_effects/fermer_shop.mp3")
son_surprise = pygame.mixer.Sound("sons/sound_effects/surprise.mp3")    
pygame.mixer.music.load(MUSIC_FOND)
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(VOLUME_FOND)


# TEXTE
font = pygame.font.SysFont("VT323", 50)

alpha = 255
direction = 0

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
                if p.c >= 15:
                    x = utiliser_item(obj.item)
                    p.c -= 15
                    if x != "cigarette_item_non":
                        p.retirer_item(obj.item) 
                    if obj.item == "couteau":
                        couteau_utilise = True
                    img_item = image(x, "png", 625, 225)
                    objet_utilisable = False
                afficher_items(image_objet, p.i)
                img1.visible = False
                img2.visible = False
                obj = None
                son_utiliser.play()
                if x == "manque d'argent":
                    img3.visible = True

            if img2.clique(event.pos):
                img1.visible = False
                img2.visible = False
                obj = None
                son_ne_pas_utiliser.play()
            if img3.clique(event.pos):
                direction = -4
                img3.visible = False
                img5.visible = True
                img9.visible = False
                img10.visible = False
                round_continue = True
<<<<<<< HEAD

            if img5.clique(event.pos) and round_continue == True:
                bouton_click = True
                clicks.append("C")

            if img6.clique(event.pos):
                revolver = image("revolver1", "png", 300, 300)
=======
                revolver = image(skin_revolver + "0", "png", 300, 300)
                
            if img5.clique(event.pos) and round_continue == True:
                bouton_click = True
                clicks.append("C")
                
            if img6.clique(event.pos) or img7.clique(event.pos):
                if img6.clique(event.pos):
                    choix_tir = 1
                else:
                    choix_tir = 2
                revolver = image(skin_revolver + str(choix_tir), "png", 300, 300)
>>>>>>> 4018894f98d9259ca0f34e34a92ce9891bbcf3b2
                img_item = image("bouton", "png", 550, 150)
                pistoletX, pistoletY = 810, 350
                if couteau_utilise == True:
                    for i in range(2):
<<<<<<< HEAD

                        tir(p, t, choix_tir)
                        son_du_tir.play()
                        p.c += 5
                        p.nouv_item()

                        tir(choix_tir)
                        ajouter_item()
                        img_item = image("bouton", "png", 0, 0)
=======
                        tir(choix_tir)
                        ajouter_item()
                        img_item = image("bouton", "png", 0, 0)
>>>>>>> 4018894f98d9259ca0f34e34a92ce9891bbcf3b2
                else:
                    tir(choix_tir)
                    ajouter_item()
                    img_item = image("bouton", "png", 0, 0)
                objet_utilisable = True
                couteau_utilise = False
                bouton_click = False
<<<<<<< HEAD

            if img7.clique(event.pos):
                revolver = image("revolver2", "png", 300, 300)
                img_item = image("bouton", "png", 550, 150)
                choix_tir = 2
                pistoletX, pistoletY = 810, 350
                if couteau_utilise == True:
                    for i in range(2):
                        tir(p, t, choix_tir)
                        son_du_tir.play()
                        p.c += 5
                        p.nouv_item()
                else:
                    tir(p, t, choix_tir)
                    p.c += 5
                    p.nouv_item()
                        tir(choix_tir)
                        ajouter_item()
                else:
                    tir(choix_tir)
                    ajouter_item()
                objet_utilisable = True
                bouton_click = False
                son_du_tir.play()

=======
            
>>>>>>> 4018894f98d9259ca0f34e34a92ce9891bbcf3b2
            if img8.clique(event.pos) and round_continue == False:
                son_clique_menu.play()
                if p.v == 0:
                    p.c = int(p.c*(1/4))
                elif p.v < 10:
                    p.v = 10
                img8.visible = False
                img9.visible = False
                img10.visible = False
                round_continue = True
<<<<<<< HEAD

=======
                defaite_played = False
                victoire_played = False
                
>>>>>>> 4018894f98d9259ca0f34e34a92ce9891bbcf3b2
                p = Player(items=[], cash=p.c)
                t = tir_control()
                ordre_balles = t.ordre_balles()
                print(ordre_balles)
<<<<<<< HEAD

                image_objet = []
                afficher_items(image_objet, p.i)

=======
                
                revolver = image(skin_revolver + "0", "png", 300, 300)
                pistoletX, pistoletY = 830, 700
                
                obj = None
                image_objet = []
                choix_tir = None
                bouton_click = False
                clicks = []
                direction = -4
            
            if img9.clique(event.pos):
                img11.visible = True
                img12.visible = True
                img13.visible = True
                son_clique_menu.play()
                pygame.mixer.music.stop()
                pygame.mixer.music.load(MUSIC_SHOP)
                pygame.mixer.music.play(-1)
                pygame.mixer.music.set_volume(VOLUME_SHOP)
            if img10.clique(event.pos):
                img11.visible = True
                img12.visible = True
                son_clique_menu.play()
                
                
            if img12.clique(event.pos):
                img11.visible = False
                img12.visible = False
                img13.visible = False
                son_fermer_shop.play()
                pygame.mixer.music.stop()
                pygame.mixer.music.load(MUSIC_FOND)
                pygame.mixer.music.play(-1)
                pygame.mixer.music.set_volume(VOLUME_FOND)
                pygame.mixer.music.load(MUSIC_FOND)
                pygame.mixer.music.play(-1)
                pygame.mixer.music.set_volume(VOLUME_FOND)
            if img13.clique(event.pos):
                if p.c >= 30:
                    img13.visible = False
                    skin_revolver = "revolver_skin"
                    p.c -= 30
                
                revolver = image(skin_revolver + "0", "png", 300, 300)
                pistoletX, pistoletY = 830, 700
                
>>>>>>> 4018894f98d9259ca0f34e34a92ce9891bbcf3b2
                obj = None
                image_objet = []
                choix_tir = None
                bouton_click = False
                clicks = []
                direction = -4
<<<<<<< HEAD


=======
            
            if img9.clique(event.pos):
                img11.visible = True
                img12.visible = True
                img13.visible = True
                son_clique_menu.play()
                pygame.mixer.music.stop()
                pygame.mixer.music.load(MUSIC_SHOP)
                pygame.mixer.music.play(-1)
                pygame.mixer.music.set_volume(VOLUME_SHOP)
            if img10.clique(event.pos):
                img11.visible = True
                img12.visible = True
                son_clique_menu.play()
                
                
            if img12.clique(event.pos):
                img11.visible = False
                img12.visible = False
                img13.visible = False
                son_fermer_shop.play()
                pygame.mixer.music.stop()
                pygame.mixer.music.load(MUSIC_FOND)
                pygame.mixer.music.play(-1)
                pygame.mixer.music.set_volume(VOLUME_FOND)
                pygame.mixer.music.load(MUSIC_FOND)
                pygame.mixer.music.play(-1)
                pygame.mixer.music.set_volume(VOLUME_FOND)
            if img13.clique(event.pos):
                if p.c >= 30:
                    img13.visible = False
                    skin_revolver = "revolver_skin"
                    p.c -= 30
                
>>>>>>> 4018894f98d9259ca0f34e34a92ce9891bbcf3b2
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
<<<<<<< HEAD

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
                            tir(p, t, choix_tir)
                            p.c += 5
                            p.nouv_item()
                    else:
                        tir(p, t, choix_tir)
                        p.c += 5
                        p.nouv_item()
                            tir(choix_tir)
                            ajouter_item()
                    else:
                        tir(choix_tir)
                        ajouter_item()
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
                            tir(p, t, choix_tir)
                            p.c += 5
                            p.nouv_item()
                    else:
                        tir(p, t, choix_tir)
                        p.c += 5
                        p.nouv_item()
                            tir(choix_tir)
                            ajouter_item()
                    else:
                        tir(choix_tir)
                        ajouter_item()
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
                            tir(p, t, choix_tir)
                            p.c += 5
                            p.nouv_item()
                    else:
                        tir(p, t, choix_tir)
                        p.c += 5
                        p.nouv_item()
                            tir(choix_tir)
                            ajouter_item()
                    else:
                        tir(choix_tir)
                        ajouter_item()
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
                            tir(p, t, choix_tir)
                            p.c += 5
                            p.nouv_item()
                    else:
                        tir(p, t, choix_tir)
                        p.c += 5
                        p.nouv_item()
=======
                
            elif event.key == pygame.K_z and round_continue == True:
                bouton_click = True
                clicks.append("Z")
                
            elif event.key == pygame.K_d or event.key == pygame.K_q and round_continue == True:
                if event.key == pygame.K_q:
                    choix_tir = 1
                else:
                    choix_tir = 2
                
            elif event.key == pygame.K_z and round_continue == True:
                bouton_click = True
                clicks.append("Z")
                
            elif event.key == pygame.K_d or event.key == pygame.K_q and round_continue == True:
                if event.key == pygame.K_q:
                    choix_tir = 1
                else:
                    choix_tir = 2
                    
                if t.bd > 0 and choix_tir == 2 or choix_tir == 1:
                    if clicks and clicks[-1] == "Z" and round_continue == True:
                        revolver = image(skin_revolver + str(choix_tir), "png", 300, 300)
                        img_item = image("bouton", "png", 550, 150)
                        pistoletX, pistoletY = 810, 350
                        if couteau_utilise == True:
                            for i in range(2):
                                tir(choix_tir)
                                ajouter_item()
                                img_item = image("bouton", "png", 0, 0)
                        else:
>>>>>>> 4018894f98d9259ca0f34e34a92ce9891bbcf3b2
                            tir(choix_tir)
                            ajouter_item()
                            img_item = image("bouton", "png", 0, 0)
                        objet_utilisable = True
                        couteau_utilise = False
                        bouton_click = False
                        
                    if choix_tir == 1:
                        clicks.append("Q")
                    else:
<<<<<<< HEAD
                        tir(choix_tir)
                        ajouter_item()
                    objet_utilisable = True
                    son_du_tir.play()
                    bouton_click = False
                    clicks.append("D")

=======
                        clicks.append("D")
    
>>>>>>> 4018894f98d9259ca0f34e34a92ce9891bbcf3b2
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
>>>>>>> 4018894f98d9259ca0f34e34a92ce9891bbcf3b2
        if t.bd > 0:
            img7.visible = True
    elif bouton_click == False:
        if img3.visible == False and img8.visible == False:
            img5.visible = True
        img6.visible = False
        img7.visible = False
<<<<<<< HEAD

    if p.v == 0 or ordre_balles == []:
=======
    
    if p.v == 0:
        if img8.visible != True:
            round_continue = False
            for i in range(len(img_false)):
                img_false[i].visible = False
            img8.visible = True
            img9.visible = True
            img10.visible = True
            if not defaite_played:
                defaite_played = True
                num = random.randint(1, 5)
                if num == 1:
                    pygame.mixer.music.set_volume(0.8)
                    son_surprise.play()

                elif num >= 2:
                    son_defaite.play()
    if ordre_balles == [] and round_continue == True:
>>>>>>> 4018894f98d9259ca0f34e34a92ce9891bbcf3b2
        round_continue = False
        for i in range(len(img_false)):
            img_false[i].visible = False
        img8.visible = True
<<<<<<< HEAD
        if p.v == 0:
            p.c = p.c//(1/4)

=======
        img9.visible = True
        img10.visible = True
        if not victoire_played:
            victoire_played = True
            son_victoire.play()
            
      
>>>>>>> 4018894f98d9259ca0f34e34a92ce9891bbcf3b2
    screen.blit(BG, (0, 0))
    screen.blit(revolver, (pistoletX, pistoletY))
    screen.blit(argent, (1600, 50))
    screen.blit(img_item, (647, 30))

    cash = font.render(str(p.c), True, (0, 0, 0))
    screen.blit(cash, (1705, 95))

    pendule = image("pendule " + str(t.b), "png", 300, 300)
<<<<<<< HEAD
    screen.blit(pendule, (1200, 500))

=======
    screen.blit(pendule, (1300, 500))
                   
>>>>>>> 4018894f98d9259ca0f34e34a92ce9891bbcf3b2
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
    img9.dessine(screen)
    img10.dessine(screen)
    img11.dessine(screen)
    img12.dessine(screen)
    img13.dessine(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
