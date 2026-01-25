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
    n = 2
    if p.c > 20:
        n = 3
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
        p.c += 5
        print("Tu dispose de", p.c, "$")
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
                if p.c < 10:
                    p.c = 10
                p = Player(3, [], p.c)
                t = tir_control()
                ordre_balles = t.ordre_balles()
                duree_round = t.b
            else:
                round_continue = False
                print("Retour au lobby 2")
pygame.quit()

# -*- coding: utf-8 -*-

class Noeud_bin:
    """
    Représente un nœud d'un arbre binaire.

    Attributs
    ---------
    e : any
        Étiquette (valeur) stockée dans le nœud.
    gauche : Noeud_bin ou None
        Fils gauche du nœud.
    droit : Noeud_bin ou None
        Fils droit du nœud.
    """

    def __init__(self, etiquette, gauche=None, droite=None):
        """
        Initialise un nœud binaire.

        Paramètres
        ----------
        etiquette : any
            Valeur stockée dans le nœud.
        gauche : Noeud_bin ou None, optionnel
            Fils gauche du nœud.
        droite : Noeud_bin ou None, optionnel
            Fils droit du nœud.
        """
        self.e = etiquette
        if type(gauche) == Noeud_bin:
            self.gauche = gauche
        else:
            self.gauche = None
        if type(gauche) == Noeud_bin:
            self.droit = droite
        else:
            self.droit = None

    def ajoute_un_fils(self, noeud):
        """
        Ajoute un fils au nœud courant.

        Le fils est ajouté à gauche si elle est vide,
        sinon il est ajouté à droite.

        Paramètres
        ----------
        noeud : Noeud_bin
            Nœud à ajouter comme fils.

        Raises
        ------
        AssertionError
            Si le paramètre n'est pas un Noeud_bin ou si
            le nœud est déjà présent.
        """
        assert type(noeud) == Noeud_bin
        assert self != noeud
        assert noeud != self.gauche and noeud != self.droit
        if self.gauche == None:
            self.gauche = noeud
        else:
            self.droit = noeud

    def __repr__(self):
        """
        Représentation officielle du nœud.
        """
        return "noeud bin : " + self.e

    def __str__(self):
        """
        Représentation lisible du nœud.
        """
        return "noeud bin : " + self.e


def nombreNoeud(arbre):
    """
    Calcule le nombre total de nœuds d'un arbre binaire.

    Paramètres
    ----------
    arbre : Noeud_bin ou None
        Racine de l'arbre.

    Returns
    -------
    int
        Nombre de nœuds dans l'arbre.
    """
    if arbre == None:
        return 0
    else:
        return 1 + nombreNoeud(arbre.gauche) + nombreNoeud(arbre.droit)


def hauteur(arbre):
    """
    Calcule la hauteur d'un arbre binaire.

    Paramètres
    ----------
    arbre : Noeud_bin ou None

    Returns
    -------
    int
        Hauteur de l'arbre (-1 si l'arbre est vide).
    """
    if arbre == None:
        return -1
    else:
        return 1 + max(hauteur(arbre.gauche), hauteur(arbre.droit))


def nombreFeuilles(arbre):
    """
    Calcule le nombre de feuilles d'un arbre binaire.

    Paramètres
    ----------
    arbre : Noeud_bin ou None

    Returns
    -------
    int
        Nombre de feuilles de l'arbre.
    """
    feuilles = 0
    if arbre == None:
        return feuilles
    else:
        for i in range(arbre):
            if hauteur(arbre[i]) == 0:
                feuilles += 1
        return feuilles


def binaireFil(A):
    """
    Teste si l'arbre est un arbre filiforme (en chaîne).

    Paramètres
    ----------
    A : Noeud_bin

    Returns
    -------
    bool
        True si l'arbre est filiforme, False sinon.
    """
    if hauteur(A) <= 0:
        return False
    elif A.gauche != None and A.droit != None:
        return False
    elif A.droit == None:
        if hauteur(A) == 1:
            return True
        else:
            return binaireFil(A.gauche)
    elif A.gauche == None:
        if hauteur(A) == 1:
            return True
        else:
            return binaireFil(A.droit)


def binaireFil2(A):
    """
    Deuxième version du test d'arbre filiforme.

    Paramètres
    ----------
    A : Noeud_bin

    Returns
    -------
    bool
        True si l'arbre est filiforme, False sinon.
    """
    if A.gauche != None and A.droit != None:
        return False
    elif A.droit == None:
        return binaireFil2(A.gauche)
    elif A.gauche == None:
        return binaireFil2(A.droit)
    else:
        return True


def localComplet(A):
    """
    Vérifie si un arbre est localement complet.

    Paramètres
    ----------
    A : Noeud_bin ou None

    Returns
    -------
    bool
        True si l'arbre est localement complet.
    """
    if A == None:
        return True
    elif A.gauche == None and A.droit == None:
        return True
    elif A.gauche == None or A.droit == None:
        return False
    else:
        return localComplet(A.gauche) and localComplet(A.droit)


def localComplet2(A):
    """
    Variante du test de complétude locale.

    Paramètres
    ----------
    A : Noeud_bin

    Returns
    -------
    bool
        True si l'arbre est localement complet.
    """
    if A.gauche == None and A.droit == None:
        return True
    elif A.gauche == None or A.droit == None:
        return False
    else:
        return localComplet2(A.gauche) and localComplet2(A.droit)


def complet(A):
    """
    Vérifie si un arbre est complet.

    Paramètres
    ----------
    A : Noeud_bin ou None

    Returns
    -------
    bool
        True si l'arbre est complet.
    """
    if A == None:
        return True
    elif hauteur(A.gauche) != hauteur(A.droit):
        return False
    else:
        return complet(A.gauche) and complet(A.droit)


def parfait(A):
    """
    Vérifie si un arbre est parfait.

    Paramètres
    ----------
    A : Noeud_bin ou None

    Returns
    -------
    bool
        True si l'arbre est parfait.
    """
    if A == None:
        return True
    elif hauteur(A.gauche) == hauteur(A.droit):
        return complet(A.gauche) and parfait(A.droit)
    elif hauteur(A.gauche) == hauteur(A.droit + 1):
        return parfait(A.gauche) and complet(A.droit)
    else:
        return False


def parcours_préfixe(A):
    """
    Effectue un parcours préfixe d'un arbre binaire.

    Paramètres
    ----------
    A : Noeud_bin ou None

    Returns
    -------
    str
        Chaîne correspondant au parcours préfixe.
    """
    if A == None:
        return ""
    else:
        return A.e + parcours_préfixe(A.gauche) + parcours_préfixe(A.droit)


def parcours_infixe(A):
    """
    Effectue un parcours infixe d'un arbre binaire.

    Paramètres
    ----------
    A : Noeud_bin ou None

    Returns
    -------
    str
        Chaîne correspondant au parcours infixe.
    """
    if A == None:
        return ""
    else:
        return parcours_infixe(A.gauche) + A.e + parcours_infixe(A.droit)


def parcours_postfixe(A):
    """
    Effectue un parcours postfixe d'un arbre binaire.

    Paramètres
    ----------
    A : Noeud_bin ou None

    Returns
    -------
    str
        Chaîne correspondant au parcours postfixe.
    """
    if A == None:
        return ""
    else:
        return parcours_postfixe(A.gauche) + parcours_postfixe(A.droit) + A.e


def estABR(A):
    """
    Vérifie si un arbre est un arbre binaire de recherche (ABR).

    Paramètres
    ----------
    A : Noeud_bin

    Returns
    -------
    bool
        True si l'arbre est un ABR.
    """
    if A.gauche == None and A.droit == None:
        return True
    elif A.gauche == None:
        return A.e > A.droit.e and estABR(A.droit)
    elif A.droit == None:
        return A.e > A.gauche.e and estABR(A.gauche)
    else:
        return A.gauche.e < A.e < A.droit.e and estABR(A.gauche) and estABR(A.droit)


def plusPetitElemABR(A):
    """
    Renvoie le plus petit élément d'un ABR.

    Paramètres
    ----------
    A : Noeud_bin

    Returns
    -------
    any
        Plus petite valeur de l'arbre.
    """
    assert estABR(A)
    if A.gauche == None:
        return A.e
    else:
        return plusPetitElemABR(A.gauche)


def plusGrandElemABR(A):
    """
    Renvoie le plus grand élément d'un ABR.

    Paramètres
    ----------
    A : Noeud_bin

    Returns
    -------
    any
        Plus grande valeur de l'arbre.
    """
    assert estABR(A)
    if A.droit == None:
        return A.e
    else:
        return plusGrandElemABR(A.droit)


def estPresentDansABR(A, n):
    """
    Vérifie si une clé est présente dans un ABR.

    Paramètres
    ----------
    A : Noeud_bin
    n : any
        Clé recherchée.

    Returns
    -------
    bool
        True si la clé est présente.
    """
    assert estABR(A)
    if A == None:
        return False
    elif n == A.e:
        return True
    elif n < A.e:
        return estPresentDansABR(A.gauche, n)
    else:
        return estPresentDansABR(A.droit, n)


def insererCleDansABR(n, A):
    """
    Insère une clé dans un arbre binaire de recherche.

    Paramètres
    ----------
    n : any
        Clé à insérer.
    A : Noeud_bin

    Returns
    -------
    Noeud_bin
        Arbre après insertion.
    """
    assert estABR(A)
    if A == None:
        return Noeud_bin(n)
    if n < A.e:
        if A.gauche == None:
            return A.ajoute_un_fils(Noeud_bin(n))
        else:
            return insererCleDansABR(n, n.gauche)
    if n > A.e:
        if A.droit == None:
            return A.ajoute_un_fils(Noeud_bin(n), a_gauche=False)
        else:
            return insererCleDansABR(n, A.droit)

        
A = Noeud_bin('A')
B = Noeud_bin('B')
C = Noeud_bin('C')
D = Noeud_bin('D')
E = Noeud_bin('E')
F = Noeud_bin('F')
G = Noeud_bin('G')
H = Noeud_bin('H')
I = Noeud_bin('I')
J = Noeud_bin('J')
K = Noeud_bin('K')
L = Noeud_bin('L')
M = Noeud_bin('M')
N = Noeud_bin('N')
O = Noeud_bin('O')
P = Noeud_bin('P')
Q = Noeud_bin('Q')

A.ajoute_un_fils(B)
A.ajoute_un_fils(C)
B.ajoute_un_fils(D)
B.ajoute_un_fils(E)
E.ajoute_un_fils(H)
E.ajoute_un_fils(I)
I.ajoute_un_fils(N)
I.ajoute_un_fils(O)
C.ajoute_un_fils(F)
C.ajoute_un_fils(G)
F.ajoute_un_fils(J)
F.ajoute_un_fils(K)
G.ajoute_un_fils(L)
G.ajoute_un_fils(M)
M.ajoute_un_fils(P)
M.ajoute_un_fils(Q)
