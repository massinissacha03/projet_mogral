# Problème du Plateau d'Échecs Mutilé - Algorithme de Hopcroft-Karp

**Auteur :** Massinissa CHABANE  
**Formation :** M1 Informatique - ARIAS  
**Université :** Université d'Orléans  
**Cours :**(Modélisation par Graphes et Algorithmes)

## Description

Ce projet implémente l'algorithme de Hopcroft-Karp pour résoudre le problème du plateau d'échecs mutilé. Le but est de déterminer s'il est possible de recouvrir entièrement un plateau d'échecs (potentiellement avec des cases retirées) avec des dominos, chaque domino couvrant exactement deux cases adjacentes.

Le problème est résolu en modélisant le plateau comme un graphe biparti :
- Les cases noires (N) forment une partition
- Les cases blanches (B) forment l'autre partition
- Les arêtes représentent les adjacences possibles entre cases

L'algorithme de Hopcroft-Karp trouve un couplage maximum dans ce graphe biparti, permettant de déterminer si un pavage complet est possible.

## Structure du projet

```
.
├── main.py              # Programme principal
├── Question4.py         # Construction du graphe GM
├── Question5.py         # Calcul des niveaux (BFS)
├── Question6.py         # Recherche de chemins augmentants (DFS)
├── Question7.py         # Une itération de Hopcroft-Karp
├── Question8.py         # Algorithme complet de Hopcroft-Karp
├── lance_test.sh        # Script de tests automatisés
├── graphe_test/         # Fichiers de test
│   ├── test1ok.txt
│   ├── test2notok.txt
│   ├── test3ok.txt
│   ├── test4notok.txt
│   └── testsujet.txt
└── rapport.pdf          # Rapport du projet
```

## Format des fichiers d'entrée

Les fichiers de test suivent ce format :
```
n
LIGNE1
LIGNE2
...
LIGNEn
```

Où :
- `n` : taille du plateau (n×n)
- `N` : case noire
- `B` : case blanche
- `X` : case retirée/mutilée

## Utilisation

### Exécution du programme

```bash
# Tester avec un fichier spécifique
python3 main.py graphe_test/test1ok.txt

# Utiliser le fichier par défaut (test_sujet.txt)
python3 main.py
```

### Lancer tous les tests

```bash
chmod +x lance_test.sh
./lance_test.sh
```

## Sortie du programme

Le programme affiche :
- `True` si un pavage complet est possible
- `False` sinon

Si le pavage est possible, un fichier `resultat.txt` est généré avec la numérotation des dominos.

## Technologies

- **Langage :** Python 3
- **Algorithme :** Hopcroft-Karp (couplage maximum dans un graphe biparti)
- **Tests :** Bash

