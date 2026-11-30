def MediaDiagonale(m):
    somma = 0
    for i in range(len(m)):
        somma += m[i][i]
    return somma / float(len(m))

def MediaDiagonaleNumPari(m):
    somma = 0
    totale = 0
    for i in range(len(m)):
        if m[i][i] % 2 == 0:
            somma += m[i][i]
            totale += 1
    return somma / float(totale)

def MediaDiagonaleSec(m):
    somma = 0
    for i in range(len(m)):
        somma += m[i][len(m) - 1 -i]
    return somma / float(len(m))

def VisualizzaMatrice(m):
    righe = len(m)
    colonne = len(m[0])

    for i in range(righe):
        for j in range(colonne):
            print(m[i][j], end="\t")
        print("")



def main():
    print("CALCOLO MEDIA DIAGONALE MATRICE QUADRATA")
    print("")
    matrice = [
        [12, 5, 8, 3, 15],
        [7, 21, 4, 9, 11],
        [16, 2, 25, 6, 13],
        [10, 18, 1, 22, 14],
        [19, 24, 17, 20, 23]
    ]
    VisualizzaMatrice(matrice)
    print("La media della diagonale e:", MediaDiagonale(matrice))

main()
