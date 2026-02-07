from Question6 import renverser

def chemins_augmentants(H, k, libres_N, libres_B):
    """
    Trouve un ensemble maximal de chemins augmentants disjoints.
    Utilise un parcours DFS sur H^T
    
    Paramètres :
        H : le graphe des niveaux 
        k : indice du dernier niveau
        libres_N : liste des sommets libres de N 
        libres_B : liste des sommets libres de B 
        
    Retour :
        chemins : liste de listes, où chaque liste est un chemin de sommets
    """
    
    H_T = renverser(H)
    
    # Ensemble pour marquer les sommets deja utilisés par un chemin validé
    utilises = set()
    chemins = []
    
    #   transformer la liste cibles en set pour la recherche rapide
    cibles = set(libres_N)
    
    # Les points de départ possibles sont les sommets libres de B

    sources = [b for b in libres_B if b in H_T]

    def dfs(u, chemin_actuel):
        """
        Fonction récursive pour trouver un chemin vers le niveau 0.
        Retourne le chemin complet (liste) si trouvé, sinon None.
        """
        # on a atteint un sommet libre de N (niveau 0)
        if u in cibles:
            return chemin_actuel + [u]
        
        if u in H_T:
            for v in H_T[u]:


                if v not in utilises:
                
                    resultat = dfs(v, chemin_actuel + [u])
                    if resultat:
                        return resultat
        return None

    # On essaie de lancer un DFS depuis chaque sommet libre de B
    for depart in sources:
        # Si ce point de départ est deja pris par un chemin précédento
        if depart in utilises:
            continue  #on ignore 
            
        chemin_trouve = dfs(depart, [])
        
        if chemin_trouve:
            # on marque tous les sommets du chemin comme utilises

            for v in chemin_trouve:
                utilises.add(v)
            
            chemins.append(chemin_trouve[::-1])

    return chemins
