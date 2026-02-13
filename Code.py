# -*- coding: utf-8 -*-


# ========= IMPORTS =========

import pygame
import random
import os


# ========= CLASSES =========

class ImageBouton:
    """
    Représente un bouton ou une image interactive dans le jeu.

    Attributes:
        item (str): Le nom de l'objet ou du bouton.
        image (pygame.Surface): L'image chargée et mise à l'échelle.
        rect (pygame.Rect): La zone rectangulaire de l'image pour la détection de clic.
        visible (bool): Indique si le bouton est visible à l'écran.
    """

    def __init__(self, nom, ext, pos, size):
        """
        Initialise un bouton avec son image et sa position.

        Args:
            nom (str): Nom du fichier image sans extension.
            ext (str): Extension du fichier image (ex: "png").
            pos (tuple): Position (x, y) du bouton à l'écran.
            size (tuple): Taille (largeur, hauteur) du bouton.
        """
        self.item = nom
        chemin = os.path.join("images", f"{nom}.{ext}")
        self.image = pygame.image.load(chemin).convert_alpha()
        self.image = pygame.transform.scale(self.image, size)
        self.rect = self.image.get_rect(topleft=pos)
        self.visible = True

    def dessine(self, surf):
        """
        Dessine le bouton sur la surface donnée si il est visible.

        Args:
            surf (pygame.Surface): La surface sur laquelle dessiner le bouton.
        """
        if self.visible:
            surf.blit(self.image, self.rect.topleft)

    def clique(self, pos):
        """
        Vérifie si le bouton a été cliqué.

        Args:
            pos (tuple): Position (x, y) du clic de la souris.

        Returns:
            bool: True si le clic est sur le bouton et que le bouton est visible.
        """
        return self.visible and self.rect.collidepoint(pos)


class Player:
    """
    Représente le joueur avec ses vies, son argent et ses items.

    Attributes:
        v (int): Nombre de vies.
        i (list): Liste des items possédés par le joueur.
        c (int): Montant d'argent du joueur.
    """

    def __init__(self, vie=3, items=[], cash=10):
        """
        Initialise un joueur.

        Args:
            vie (int, optional): Nombre initial de vies. Defaults to 3.
            items (list, optional): Liste initiale d'items. Defaults to [].
            cash (int, optional): Argent initial. Defaults to 10.
        """
        self.v = vie
        self.i = items
        self.c = cash

    def nouv_item(self):
        """
        Ajoute un item aléatoire depuis la liste globale `items_possibles` au joueur.
        """
        x = random.randint(0, len(items_possibles)-1)
        return self.i.append(items_possibles[x])
    
    def retirer_item(self, a_retirer):
        """
        Retire un item spécifique du joueur s'il existe.

        Args:
            a_retirer (str): Nom de l'item à retirer.

        Returns:
            list: Liste mise à jour des items du joueur.
        """
        x = self.i
        for i in range(len(x)):
            if x[i] == a_retirer:
                del x[i]
                return x
        return x


class tir_control:
    """
    Contrôle la génération et la gestion des balles pour le tir.

    Attributes:
        b (int): Nombre total de balles.
        vb (int): Balles à tirer devant.
        bb (int): Balles à tirer derrière.
        bd (int): Balles à tirer devant restantes.
    """

    def __init__(self):
        """
        Initialise le tir avec un nombre aléatoire de balles et leur répartition.
        """
        self.b = random.randint(9, 12)
        self.vb = int(self.b * (random.randrange(40, 80, 10) / 100))
        if self.vb <= 3:
            self.vb = 4
        self.bb = self.b - self.vb
        self.bd = self.vb # balles à tirer devant restantes

    def ordre_balles(self):
        """
        Génère une liste représentant l'ordre des balles (1=devant, 2=derrière).

        Returns:
            list: Liste d'entiers représentant l'ordre des balles.
        """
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
        """
        Met à jour le nombre de balles après un tir.

        Args:
            nbr_tirs_vb (int): Nombre de balles tirées devant.
            nbr_tirs_bb (int): Nombre de balles tirées derrière.

        Returns:
            tuple: (b, vb, bb) mis à jour.
        """
        self.b -= nbr_tirs_vb + nbr_tirs_bb
        self.vb -= nbr_tirs_vb
        self.bb -= nbr_tirs_bb
        return self.b, self.vb, self.bb


# ========= FONCTIONS =========

def tir(choix_tir):
    """
    Effectue un tir selon le choix du joueur.

    Args:
        choix_tir (int): 1 pour tirer sur soi, 2 pour tirer en face.

    Effets:
        - Met à jour les vies du joueur si touché.
        - Joue les sons appropriés.
        - Met à jour le nombre de balles.
        - Ajoute de l'argent au joueur (+5 par tir réussi).
    """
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
    """
    Affiche tous les items du joueur sous forme de boutons dans une grille.

    Args:
        objet (list): Liste qui sera remplie par les boutons ImageBouton.
        inventaire (list): Liste des items du joueur.
        posX (int, optional): Position X de départ. Defaults to 430.
        posY (int, optional): Position Y de départ. Defaults to 570.
        size (tuple, optional): Taille de chaque bouton. Defaults to (250, 250).
    """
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
    """
    Applique l'effet d'un item sélectionné par le joueur.

    Args:
        item (str): Nom de l'item à utiliser.

    Returns:
        str: Nom de l'image ou de l'effet associé à l'utilisation de l'item.
    """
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
    """
    Ajoute aléatoirement un item au joueur si l'inventaire n'est pas plein (max 8 items).
    """
    if len(p.i) < 8:
        x = random.randint(1, 2)
        if x == 1:
            p.nouv_item()


def image(nom, ext, x=1920, y=1080):
    """
    Charge et met à l'échelle une image depuis le dossier "images".

    Args:
        nom (str): Nom du fichier image sans extension.
        ext (str): Extension du fichier image.
        x (int, optional): Largeur souhaitée. Defaults to 1920.
        y (int, optional): Hauteur souhaitée. Defaults to 1080.

    Returns:
        pygame.Surface: L'image chargée et mise à l'échelle.
    """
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

# IMAGE BOUTON
img1 = ImageBouton("item_oui", "png", (700, 50), (150, 150))            # accepter l'utilisation
img2 = ImageBouton("item_non", "png", (1085, 50), (150, 150))           # refuser l'utilisation
img3 = ImageBouton("bouton_jouer", "png", (760, 450), (400, 150))       # bouton "jouer"
img4 = ImageBouton("loupe_def", "png", (660, 200), (600, 400))          # bouton inspecter
img5 = ImageBouton("shoot", "png", (1650, 775), (225, 225))             # bouton pour le tir
img6 = ImageBouton("bouton_tir_joueur", "png", (670, 500), (250, 100))  # tir sur soi
img7 = ImageBouton("bouton_tir_ennemi", "png", (1010, 500), (250, 100)) # tir en face
img8 = ImageBouton("bouton_rejouer", "png", (760, 450), (400, 150))     # bouton rejouer
img9 = ImageBouton("bouton_shop", "png", (760, 650), (400, 150))        # bouton boutique
img10 = ImageBouton("bouton_credits", "png", (760, 850), (400, 150))    # bouton crédits
img11 = ImageBouton("boite", "png", (435, 20), (1050, 1050))            # fond boutique / crédits
img12 = ImageBouton("item_non", "png", (1400, 50), (100, 100))          # fermer fond boutique / crédits

img13 = ImageBouton("bouton_achat", "png", (525, 300), (250, 100))      # bouton achat skin bleu
img14 = ImageBouton("bouton_achat", "png", (825, 300), (250, 100))      # bouton achat skin vert
img15 = ImageBouton("bouton_achat", "png", (1125, 300), (250, 100))     # bouton achat skin rouge
img16 = ImageBouton("bouton_achat", "png", (525, 600), (250, 100))      # bouton achat skin violet

img17 = ImageBouton("revolver_bleu0", "png", (500, 50), (300, 300))     # revolver skin vert
img18 = ImageBouton("revolver_vert0", "png", (800, 50), (300, 300))     # revolver skin bleu
img19 = ImageBouton("revolver_rouge0", "png", (1100, 50), (300, 300))   # revolver skin rouge
img20 = ImageBouton("revolver_violet0", "png", (500, 350), (300, 300))  # revolver skin violet

img21 = ImageBouton("texte_credits", "png", (500, 150), (800, 800))     # texte des crédits
img22 = ImageBouton("victoire", "png", (550, 50), (0, 0))               # texte victoire / défaite
img23 = ImageBouton("texte_prix", "png", (630, 800), (700, 150))        # texte prix skin

img_false = [img1, img2, img4, img5, img6, img7, img8, img11, img12, img13, img14, img15, img16, img17, img18, img19, img20, img21, img22, img23]
for i in range(len(img_false)):
    img_false[i].visible = False

skin_revolver = "revolver"

# IMAGE
BG = image("BG", "png")                                     # background
revolver = image(skin_revolver + "0", "png", 300, 300)      # pistolet
vie = image("Vie", "png", 125, 125) # vie
argent_bg = image("argent_bg", "png", 300, 175)             # background argent
argent = image("argent", "png", 100, 100)
balles = image("balles", "png", 75, 75)                     # balles à tirer en face restantes
img_item = image("bouton", "png", 0, 0)                     # texte utilisation items
pendule = image("pendule " + str(t.b), "png", 300, 300)     # pendule du nombre de balles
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
jouer_ou_rejouer = "jouer"

# SON
MUSIC_FOND = "sons/musiques/main.mp3"
VOLUME_FOND = 0.1
MUSIC_SHOP = "sons/musiques/Shop.mp3"
VOLUME_SHOP = 0.3
MUSIC_MENU = "sons/musiques/Menu.mp3"
VOLUME_MENU = 0.3
son_du_tir = pygame.mixer.Sound("sons/sound_effects/tir_revolver.mp3")
son_mort = pygame.mixer.Sound("sons/sound_effects/scream.mp3")
son_clique_menu = pygame.mixer.Sound("sons/sound_effects/clique_menu.mp3")
son_ne_pas_utiliser = pygame.mixer.Sound("sons/sound_effects/ne_pas_utiliser.mp3")  
son_utiliser = pygame.mixer.Sound("sons/sound_effects/utiliser.mp3")
son_victoire = pygame.mixer.Sound("sons/sound_effects/victoire.mp3")
son_defaite = pygame.mixer.Sound("sons/sound_effects/defaite.mp3")
son_fermer_shop = pygame.mixer.Sound("sons/sound_effects/fermer_shop.mp3")
son_surprise = pygame.mixer.Sound("sons/sound_effects/surprise.mp3")
son_couteau_item = pygame.mixer.Sound("sons/sound_effects/couteau.mp3")    
son_cigarette_item_oui = pygame.mixer.Sound("sons/sound_effects/cigarette.mp3")
son_biere_item = pygame.mixer.Sound("sons/sound_effects/biere.mp3")
son_loupe_item_vraie, son_loupe_item_blanc = pygame.mixer.Sound("sons/sound_effects/loupe.mp3"), pygame.mixer.Sound("sons/sound_effects/loupe.mp3")
pygame.mixer.music.load(MUSIC_MENU)
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(VOLUME_MENU)


# TEXTE
font = pygame.font.SysFont(None, 50)

# FADE IN / OUT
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
                        son = globals()[f"son_{x}"]
                        son.play()
                    if obj.item == "couteau":
                        couteau_utilise = True
                        son_couteau_item.play()
                    objet_utilisable = False
                    img_item = image(x, "png", 625, 225)
                else:
                    x = "manque_argent"
                    img_item = image(x, "png", 625, 250)
                afficher_items(image_objet, p.i)
                img1.visible = False
                img2.visible = False
                obj = None
                son_utiliser.play()
                    
                    
            if img2.clique(event.pos):
                img1.visible = False
                img2.visible = False
                obj = None
                son_ne_pas_utiliser.play()
                
            if img3.clique(event.pos):
                direction = -4
                img3.visible = False
                img9.visible = False
                img10.visible = False
                img5.visible = True
                round_continue = True
                revolver = image(skin_revolver + "0", "png", 300, 300)
                pygame.mixer.music.stop()
                pygame.mixer.music.load(MUSIC_FOND)
                pygame.mixer.music.play(-1)
                pygame.mixer.music.set_volume(VOLUME_SHOP)
                
            if img5.clique(event.pos) and round_continue == True:
                bouton_click = True
                clicks.append("C")
                
            if img6.clique(event.pos) or img7.clique(event.pos):
                if img6.clique(event.pos):
                    choix_tir = 1
                else:
                    choix_tir = 2
                revolver = image(skin_revolver + str(choix_tir), "png", 300, 300)
                img_item = image("bouton", "png", 550, 150)
                pistoletX, pistoletY = 810, 350
                if couteau_utilise == True:
                    for i in range(2):
                        tir(choix_tir)
                        ajouter_item()
                        img_item = image("bouton", "png", 0, 0)
                else:
                    tir(choix_tir)
                    ajouter_item()
                    img_item = image("bouton", "png", 0, 0)
                objet_utilisable = True
                couteau_utilise = False
                bouton_click = False
            
            if img8.clique(event.pos) and round_continue == False:
                son_clique_menu.play()
                if p.v == 0:
                    p.c = int(p.c*(1/4))
                elif p.v < 10:
                    p.v = 10
                for i in (img8, img9, img10, img22):
                    i.visible = False
                round_continue = True
                defaite_played = False
                victoire_played = False
                
                p = Player(items=[], cash=p.c)
                t = tir_control()
                ordre_balles = t.ordre_balles()
                print(ordre_balles)
                
                revolver = image(skin_revolver + "0", "png", 300, 300)
                pistoletX, pistoletY = 830, 700
                obj = None
                image_objet = []
                choix_tir = None
                bouton_click = False
                clicks = []
                direction = -4
                pygame.mixer.music.stop()
                pygame.mixer.music.load(MUSIC_FOND)
                pygame.mixer.music.play(-1)
                pygame.mixer.music.set_volume(VOLUME_FOND)
                
            if img9.clique(event.pos):
                for i in (img11, img12, img13, img14, img15, img16, img17, img18, img19, img20, img23):
                    i.visible = True
                for j in (img3, img8, img9, img10, img22):
                    j.visible = False
                son_clique_menu.play()
                pygame.mixer.music.stop()
                pygame.mixer.music.load(MUSIC_SHOP)
                pygame.mixer.music.play(-1)
                pygame.mixer.music.set_volume(VOLUME_SHOP)
                
            if img10.clique(event.pos):
                for i in (img3, img8, img9, img10, img22):
                    i.visible = False
                for j in (img11, img12, img21):
                    j.visible = True
                son_clique_menu.play()
                pygame.mixer.music.stop()
                
            if img12.clique(event.pos):
                for i in (img11, img12, img13, img14, img15, img16, img17, img18, img19, img20, img21, img23):
                    i.visible = False
                for j in (img3, img8, img9, img10, img22):
                    j.visible = True
                if jouer_ou_rejouer == "rejouer":
                    img8.visible = True
                    img3.visible = False
                else:
                    img3.visible = True
                    img8.visible = False
                son_fermer_shop.play()
                pygame.mixer.music.stop()
                pygame.mixer.music.load(MUSIC_MENU)
                pygame.mixer.music.play(-1)
                pygame.mixer.music.set_volume(VOLUME_MENU)
                
            if img13.clique(event.pos) or img14.clique(event.pos) or img15.clique(event.pos) or img16.clique(event.pos):
                if p.c >= 30:
                    if img13.clique(event.pos):
                        img13.visible = False
                        skin_revolver = "revolver_bleu"
                    if img14.clique(event.pos):
                        img14.visible = False
                        skin_revolver = "revolver_vert"
                    if img15.clique(event.pos):
                        img15.visible = False
                        skin_revolver = "revolver_rouge"
                    if img16.clique(event.pos):
                        img16.visible = False
                        skin_revolver = "revolver_violet"
                    p.c -= 30
                
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
            for i in range(len(image_objet)):
                if image_objet[i].clique(event.pos) and round_continue == True:
                    img4 = ImageBouton(image_objet[i].item + "_def", "png", (660, 200), (600, 400))
                    img4.visible = True
        
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 3:
            for i in range(len(image_objet)):
                if round_continue == True:
                    img4.visible = False
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                run = False
                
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
                            tir(choix_tir)
                            ajouter_item()
                            img_item = image("bouton", "png", 0, 0)
                        objet_utilisable = True
                        couteau_utilise = False
                        bouton_click = False
                        
                    if choix_tir == 1:
                        clicks.append("Q")
                    else:
                        clicks.append("D")
    
    afficher_items(image_objet, p.i)
    
    if bouton_click == True:
        img5.visible = False
        img6.visible = True
        if t.bd > 0:
            img7.visible = True
    elif bouton_click == False and img3.visible == False and img8.visible == False and img11.visible == False:
        img5.visible = True
        img6.visible = False
        img7.visible = False
        
    
    if (p.v == 0 or ordre_balles == []) and round_continue == True:
        if img8.visible != True:
            round_continue = False
            for i in range(len(img_false)):
                img_false[i].visible = False
            img8.visible = True
            img9.visible = True
            img10.visible = True
            jouer_ou_rejouer = "rejouer"
            if p.v == 0:
                img22 = ImageBouton("gameover", "png", (550, 50), (800, 400))
                img22.visible = True
                if not defaite_played:
                    defaite_played = True
                    num = random.randint(1, 5)
                    if num == 1:
                        pygame.mixer.music.set_volume(0.8)
                        son_surprise.play()
                    elif num >= 2:
                        son_defaite.play()
            else:
                img22 = ImageBouton("victoire", "png", (550, 50), (800, 400))
                img22.visible = True
                if not victoire_played:
                    victoire_played = True
                    son_victoire.play()
            pygame.mixer.music.stop()
            pygame.mixer.music.load(MUSIC_MENU)
            pygame.mixer.music.play(-1)
            pygame.mixer.music.set_volume(VOLUME_MENU)
      
    screen.blit(BG, (0, 0))
    screen.blit(revolver, (pistoletX, pistoletY))
    
    pendule = image("pendule " + str(t.b), "png", 300, 300)
    screen.blit(pendule, (1300, 500))
                   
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
    
    if not img3.visible and not img8.visible:
        screen.blit(argent_bg, (1590, 25))
        screen.blit(argent, (1760, 55))
        screen.blit(img_item, (647, 30))
    
        cash = font.render(str(p.c), True, (0, 0, 0))
        screen.blit(cash, (1675, 95))
    
    k = [img1, img2, img3, img4, img5, img6, img7, img8, img9, img10, img11, img12, img13, img14, img15, img16, img17, img18, img19, img20, img21, img22, img23]
    for i in range(len(k)):
        k[i].dessine(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
