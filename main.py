import sys
from Question8 import hopcroft_karp

def lire_fichier(chemin_fichier):
    """
    Lit le fichier d'entrée.
    """
    try:
        with open(chemin_fichier, 'r') as f:
            lignes = [l.strip() for l in f.readlines() if l.strip()]
        
        n = int(lignes[0])
        grille = [list(ligne) for ligne in lignes[1:]]
        
        if len(grille) != n:
            print(f"Attention : La grille a {len(grille)} lignes, attendu {n}.")
        
        return n, grille
    except Exception as e:
        print(f"Erreur de lecture du fichier : {e}")
        sys.exit(1)

def construire_graphe_depuis_grille(n, grille):
    """
    Transforme la grille en graphe.
    """
    N_set = set()
    B_set = set()
    E = []
    
    for r in range(n):
        for c in range(n):
            case = grille[r][c]
            if case == 'X':
                continue
                
            u = (r, c)
            if case == 'N':
                N_set.add(u)
            elif case == 'B':
                B_set.add(u)
            
            # Voisins Droite et Bas
            if c + 1 < n and grille[r][c+1] != 'X':
                E.append((u, (r, c+1)))
            if r + 1 < n and grille[r+1][c] != 'X':
                E.append((u, (r+1, c)))
                
    return N_set, B_set, E
def ecrire_sortie(n, grille_orig, matching, nom_fichier_sortie="resultat.txt"):
    """
    Génère le fichier de sortie avec les numéros triés.
    """
    # Creer une grille vide
    resultat = [['X'  if grille_orig[r][c] == 'X' else ' ' for c in range(n)] for r in range(n)]
    
    # On trie les arêtes selon la coordonnée minimale 
    matching_trie = sorted(list(matching), key=lambda x: min(x))

    #  Remplir avec les numeros
    domino_id = 1
    for (u, v) in matching_trie:
        r1, c1 = u
        r2, c2 = v
        
        resultat[r1][c1] = str(domino_id)
        resultat[r2][c2] = str(domino_id)
        domino_id += 1
        
    with open(nom_fichier_sortie, 'w') as f:
        for ligne in resultat:
            ligne_formatee = " ".join(f"{val:>3}" for val in ligne)
            f.write(ligne_formatee + "\n")
            
    print(f"\n--- Contenu généré dans {nom_fichier_sortie} ---")
    for ligne in resultat:
        print(" ".join(f"{val:>3}" for val in ligne))
    print("--------------------------------------------------")
    
    
def main():
    if len(sys.argv) > 1:
        fichier_entree = sys.argv[1]
    else:
        fichier_entree = "test_sujet.txt" 

    n, grille = lire_fichier(fichier_entree)
    N_set, B_set, E = construire_graphe_depuis_grille(n, grille)
    
    nb_cases_utiles = len(N_set) + len(B_set)

    if len(N_set) != len(B_set):
        print("False") 
        return

    matching = hopcroft_karp(N_set, B_set, E)
    
    est_possible = (len(matching) * 2 == nb_cases_utiles)
    
    print(est_possible)
    
    if est_possible:
        ecrire_sortie(n, grille, matching)

if __name__ == "__main__":
    main()