#!/bin/bash

GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m' 



for f in ./graphe_test/test*.txt; do
    echo -n "Test du fichier $f : "
    
    OUTPUT=$(python3 main.py "$f")
    
    if echo "$OUTPUT" | grep -q "True"; then
        echo -e "${GREEN}PAVAGE POSSIBLE (True)${NC}"


    elif echo "$OUTPUT" | grep -q "False"; then
        echo -e "${RED}IMPOSSIBLE (False)${NC}"
    else
        echo "ERREUR / SORTIE INATTENDUE"
        echo "$OUTPUT"
    fi
    echo "------------------------------------------"
done

echo "Tests terminés."
