def construire_GM(N, B, E, M):
    """
    Construit le graphe orienté G_M utilisé dans l'algorithme de Hopcroft-Karp.
    
    parametres :
        N : ensemble (ou liste) des sommets du cOté gauche
        B : ensemble (ou liste) des sommets du cOté droit
        E : liste d'aretes non orientées (u, v)
        M : couplage dans E
    
    Retour :
        GM : dictionnaire d'adjacence représentant les arcs orientés
    """

    # on convertit les ensemble en sets
    N = set(N)
    B = set(B)

    
    M_norm = {frozenset(e) for e in M}

    # Graphe orient :  sommet -> voisins
    GM = {v: set() for v in N.union(B)}

    for (x, y) in E:

        if x in N and y in B:
            n, b = x, y
            
        elif y in N and x in B:
            
            n, b = y, x
        else:
            raise ValueError(f"L'arête {(x, y)} ne relie pas N à B.")
        
    #Transforme l’arête en frozenset pour comparaison.
        edge = frozenset((n, b))

        # Orientation selon le couplage
        if edge in M_norm:
            # arEte du couplage   B -> N
            GM[b].add(n)
        else:
            # N -> B
            GM[n].add(b)

    return GM
