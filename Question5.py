from collections import deque
from Question4 import construire_GM 

def construire_niveaux(GM, N, B, M):
    """
    Construit le graphe des niveaux H sous-graphe de GM
    Ne garde que les arcs (u, v) tels que niveau(v) = niveau(u) + 1
    et niveau(v) <= k
    """

    sommets_dans_M = {u for e in M for u in e}
    libres_N = [u for u in N if u not in sommets_dans_M]
    libres_B = [u for u in B if u not in sommets_dans_M]

    # BFS pour calculer les distances 
    dist = {v: float('inf') for v in GM}
    queue = deque()

    for u in libres_N:
        dist[u] = 0
        queue.append(u)

    while queue:
        u = queue.popleft()
        for v in GM[u]:
            if dist[v] == float('inf'):
                dist[v] = dist[u] + 1
                queue.append(v)

    # k = plus petite distance d’un sommet libre de B
    # Si aucun chemin n'est trouvé, k reste infini
    k = min((dist[b] for b in libres_B), default=float('inf'))

    if k == float('inf'):
        return {}, float('inf')

    # Construire le graphe H 
    # ON garde que les sommets qui sont de distance <= k
    H_adj = {v: [] for v in GM if dist[v] <= k}

    for u in H_adj:
        # si u est au niveau k il ne peut pas avoir de successeur dans H
        if dist[u] < k: 
            for v in GM[u]:
                #  on ne garde l'arc que si v est au niveau exact suivant
                if dist.get(v) == dist[u] + 1:
                    H_adj[u].append(v)

    return H_adj, k
