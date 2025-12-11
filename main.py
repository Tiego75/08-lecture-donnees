"""Programme principal pour l'analyse de listes d'entiers stockées dans un fichier CSV."""

import csv

FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    l = []
    with open(filename, mode='r', encoding ='utf8') as f:
        r = csv.reader(f, delimiter=';')
        l = list(r)
        for i, rest in enumerate(l):
            for j in range(len(rest)):
                l[i][j] = int(l[i][j].strip())
    return l

def get_list_k(data, k):
    """Retourne la liste d'entiers à la ligne k du tableau data."""
    l=[]
    for i in range(len(data[k])):
        l.append(int(data[k][i]))
    return l

def get_first(l):
    """Retourne le premier élément de la liste l."""
    return l[0]

def get_last(l):
    """Retourne le dernier élément de la liste l."""
    return l[-1]

def get_max(l):
    """Retourne le maximum de la liste l."""
    max_val = l[0]
    for i in l:
        max_val = max(max_val, i)
    return max_val

def get_min(l):
    """Retourne le minimum de la liste l."""
    min_val = l[0]
    for i in l:
        min_val = min(min_val, i)
    return min_val

def get_sum(l):
    """Retourne la somme des éléments de la liste l."""
    somme = 0
    for i in l:
        somme+= int(i)
    return somme


#### Fonction principale


def main():
    """Fonction principale du programme."""

    data = read_data(FILENAME)
    for i, l in enumerate(data):
        print(i, l)
    k = 37
    print(k, get_list_k(data, 37))
    print("max of line 37 is : ",get_max(get_list_k(data, 37)))
    print("min of line 37 is : ",get_min(get_list_k(data, 37)))
    print("sum of line 37 is : ",get_sum(get_list_k(data, 37)))


if __name__ == "__main__":
    main()
