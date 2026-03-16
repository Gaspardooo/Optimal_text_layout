import numpy as np
import time
import matplotlib.pyplot as plt

#%%

def extraire_texte(nom_fichier):
    ''' 
    Cette fonction permet d'extraire le texte sous forme de liste de mots à partir.
    d'un fichier .txt
    '''
    
    with open(nom_fichier, "r") as f:
        contenu = f.read()
        mots = contenu.split()
    return mots

#%%

def reecrire(tab_final, nom_final):
    ''' 
    Cette fonction permet de convertir un tableau de mots en un fichier .txt .
    '''
    
    with open(nom_final, "w") as f:
        for ligne in (tab_final):
            for mot in ligne:
                f.write(mot+" ")
            f.write("\n")
    return
   
#%%
def lire_fichier(nom_fichier):
    '''
    Cette fonction permet d'ouvrir un fichier et de l'écrire dans la console. 
    '''
    
    with open(nom_fichier, "r") as f:
        mots = f.read()
        print(mots)
        
#%% Tests
mots = extraire_texte("recherche_p1.txt")
reecrire([mots], "final.txt")
lire_fichier("final.txt")

#%%

def convertir_texte(nom_fichier):
    '''
    Cette fonction convertit un texte en un tabelau de longueurs.
    '''
    
    with open(nom_fichier, "r") as f:
        contenu = f.read()
    taille_mot=[]
    for mot in contenu.split():
        taille_mot.append(len(mot))
    return np.array(taille_mot)


#%%
def longueur(mots):
    """
    Calcul la longueur d'une suite de caractères (en comptant les espaces).
    """
    
    if len(mots)==0:
        return 0
    
    long=len(mots)-1 #on ajoute les espaces
    
    for k in mots:
        long+=k
        
    return long

#%%

def cout(mots,L):
    """
    Calcul le coût d'une ligne de taille L (à partir des espaces restants en fin de ligne).
    """
    if len(mots)==0:
        return 0
    
    C=L-longueur(mots)
    if C<0:
        return float("inf") # si on dépasse la longueur de la ligne 
    
    return C**2
   
    
#%%

def determine_cout_aux(mots,L,d):
    """
    Fonction auxiliaire pour la fonction récursive avec mémoïsation.
    """
    #cas de base 
    if longueur(mots)<=L:
        return cout(mots,L)
    
    #cas general
    key_mots=len(mots)
    
    #si on a deja calculé la valeur
    if key_mots in d:
        return d[key_mots]
    
    else:
        d[key_mots]= min(determine_cout_aux(mots[:i], L,d)+cout(mots[i:],L) for i in range(len(mots)))
       
        
    return d[key_mots]

#%%

def determine_cout_mem(mots,L):
    """ 
    Détermine le côut optimal pour un texte réparti sur des lignes de L caractères en suivant
    un modèle récursif avec mémoïsation.
    """
    d={}
    #on initialise le dictionnaire avec les cas de base
    k=0
    
    #tant que tous les mots rentrent sur une ligne
    while longueur(mots[:k])<=L:
        d[k]=cout(mots[:k], L)
        k+=1
        if k > len(mots) :
            return d
        
    return determine_cout_aux(mots, L, d)
    

#%%
"""
Test
"""
mots=convertir_texte("recherche_p1.txt")
d=determine_cout_mem(mots, 80) 
print("Coût de la mise en page optimale : ",d)
        
#%%
def determine_cout_dynamique(mots, L):
    '''
    Détermine le côut optimal pour un texte réparti sur des lignes de L caractères selon la stratégie dynamique.
    '''
    n = len(mots)
    d = {0: 0}  # coût nul pour 0 mot

    for i in range(1, n + 1):
        cout_opt = float("inf") #on initialse le coup optimal
        j=i-1
        while j >= 0 and longueur(mots[j:i]) <= L:
            cout_temp = d[j] + cout(mots[j:i], L)
            if cout_temp < cout_opt:
                cout_opt = cout_temp
            j-=1
                    
        d[i] = cout_opt
            
    return d

                
#%%
"""
Test
"""
mots=convertir_texte("recherche_p1.txt") 
d=determine_cout_dynamique(mots, 80) 
n=len(mots)
print("Coût de la mise en page optimale : ",d[n])

          
#%%
"""
Test
"""
mots=convertir_texte("recherche_complet.txt")
d=determine_cout_dynamique(mots, 80) 
n=len(mots)
print("Coût de la mise en page optimale : ",d[n])
 

#%%
def determine_mise_en_page(mots, L):
    '''
    Détermine la mise en page optimale d'un texte à partir des calculs de couts de manière
    dynamique.
    Renvoie une liste ou lignes[i] représente le nombre de mots à mettre sur la dernière lignes
    '''
    
    d = determine_cout_dynamique(mots, L)
    n = len(mots)
    lignes = []
    i = n

    while i > 0:
        # Chercher le j tel que d[i] == d[j] + cout(mots[j:i], L)
        j=i-1 
        while j>=0 and longueur(mots[j:i]) <= L:
            if d[i] == d[j] + cout(mots[j:i], L):
                lignes.append(i - j)
                i = j
            j-=1

    # On a rempli de la fin vers le début, il faut inverser la liste
    return lignes[::-1]

#%%
"""
Test
"""
mots=convertir_texte("recherche_p1.txt")
print(determine_mise_en_page(mots, 80))

#%%

def met_en_page(nom_fichier,mise_en_page,nom_nouveau_fichier):
    '''
    Cette fonction remet en page nom_fichier dans un nouveau_fichier le texte sous sa forme 
    optimale (coût minimal) à partir de mise_en_page.
    '''
    
    mots=extraire_texte(nom_fichier)
    
    ind=0
    with open(nom_nouveau_fichier, "w") as f:
        for ligne in (mise_en_page):
            for k in range(ligne):
                f.write(mots[ind]+" ")
                ind+=1
            f.write("\n")
    return
    
        
#%%
mots=convertir_texte("recherche_complet.txt")
mise_en_page=determine_mise_en_page(mots, 80)
met_en_page("recherche_complet.txt", mise_en_page,"mise_en_page_complet")

#%% Calcul de complexité

def mesure_temps_exec(f, nb_point_max,unite, nb_point_min=1):
    '''
    Cette fonction mesure la complexité expérimentale d'une fonction en affichant 
    nb_points_max points tout les unite mots.
    Ainsi, pour nb_points_max=200 et unite = 10, on affiche la durée de la fonction 
    de 10 à 2000 mots tous les 10 mots.
    '''

    temps = []
    mots=convertir_texte("recherche_complet.txt")
    
    for k in range(nb_point_min, nb_point_max + 1):
        temps_tot = 0
        print("nb_point : " + str(k*unite))
        liste_test = mots[:(k*unite)]
        
        t0 = time.time()
        mise_en_page = f(liste_test, 80)
        t1 = time.time()
        temps_tot += (t1 - t0)

        temps.append(temps_tot)

    nb_point = [k*unite for k in range(nb_point_min, nb_point_max + 1)]

    # Tracer les temps mesurés
    plt.plot(nb_point, temps, label="Temps d'exécution", color='blue')



    # Légendes et titres
    plt.xlabel("Nombre de mots")
    plt.ylabel("Temps d'exécution (s)")
    plt.title("Temps d'exécution en fonction du nombre de mots")
    plt.legend()
    plt.show()
    return
        
#%% Fonction qui ont permis les calculs de complexités expérimentales du compte-rendu

mesure_temps_exec(determine_cout_mem, 8,100)
mesure_temps_exec(determine_cout_dynamique, 200,10)

            
        
    
    
    