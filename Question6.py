def renverser(H):
    """
    Calcule la transposée H^T du graphe H.
    Inverse le sens de tous les arcs.
    
    Paramètres :
        H : dictionnaire d'adjacence 
            
    Retour :
        H_T : dictionnaire d'adjacence transposé 
    """
 
    H_T = {u: [] for u in H}

    for u, voisins in H.items():
        for v in voisins:

            if v in H_T:
                H_T[v].append(u)
            else:

                H_T[v] = [u]

    return H_T
