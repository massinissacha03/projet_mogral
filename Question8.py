from Question4 import construire_GM
from Question5 import construire_niveaux
from Question7 import chemins_augmentants

def hopcroft_karp(N, B, E):
    """
    Implemente l'algorithme de Hopcroft-Karp pour trouver un couplage maximum
    dans un graphe biparti
    
    Parametres :
        N : ensemble des sommets de la partition N (cases noires)
        B : ensemble des sommets de la partition B (cases blanches)
        E : liste des arêtes du graphe (liste de tuples)
    
    Retour :
        M_final : le couplage maximum
    """
    
    M = set()

    while True:
        
        # on convertit M en liste pour iterer 
        M_liste = list(M)
        
        # Construction du graphe orienté
        GM = construire_GM(N, B, E, M_liste)
        
        # Construction du graphe des niveaux et calcul de la distance k
        H, k = construire_niveaux(GM, N, B, M_liste)
        
        #      si k est infini, aucun chemin augmentant n'existe.
        # Le couplage actuel est donc maximum.
        if k == float('inf'):
            break
            
        #    recherche de chemins 
        
        sommets_couverts = set()
        for arete in M:
            for u in arete:
                sommets_couverts.add(u)
                
        libres_N = [u for u in N if u not in sommets_couverts]
        libres_B = [u for u in B if u not in sommets_couverts]
        
        
        # On cherche un ensemble maximal de chemins disjoints dans H
        chemins = chemins_augmentants(H, k, libres_N, libres_B)
        
        # Si aucun chemin n'est retourné malgré k < inf, on arrête
        if not chemins:
            break
            
        #       M = M XOR P
        
        for chemin in chemins:

            for i in range(len(chemin) - 1):
                u = chemin[i]
                v = chemin[i+1]
                
                arete = frozenset({u, v})
                
                if arete in M:
                    M.remove(arete) 
                else:
                    M.add(arete)    


    return [tuple(arete) for arete in M]
