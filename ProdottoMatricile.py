import random

def CaricaMatrice(r1, c, c2):
    colonna1 = c
    riga2 = c
    
    mat1 = [0]*r1
    for i in range(r1):
        r = [0]*colonna1
        mat1[i] = r
    for i in range(r1):
        for j in range(colonna1):
            mat1[i][j] = random.randint(1, 20)

    mat2 = [0]*riga2
    for i in range(riga2):
        r = [0]*c2
        mat2[i] = r
    for i in range(riga2):
        for j in range(c2):
            mat2[i][j] = random.randint(1, 20)

    return mat1, mat2


def VisualizzaMatrice(m):
    righe = len(m)
    colonne = len(m[0])

    for i in range(righe):
        for j in range(colonne):
            print(m[i][j], end="\t")
        print("")

def ProdottoMatrici(matA, matB):
    riga1 = len(matA)
    colonna1 = len(matA[0])
    riga2 = len(matB)
    colonna2 = len(matB[0])

    matC = [0]*riga1
    for i in range(riga1):
        riga = [0]*colonna2
        matC[i] = riga

    for i in range(riga1):
        for j in range(colonna2):
            for k in range(riga2):
                matC[i][j] += matA[i][k]*matB[k][j]
    return matC

def main():
    print("\nPRODOTTO MATRICIALE\n")
    r1 = int(input("Inserire numero di righe della matrice A: "))
    c1 = int(input("Inserire numero di colonne della matrice A: "))
    c2 = int(input("Inserire numero di colonne della matrice B: "))

    matrice1, matrice2 = CaricaMatrice(r1, c1, c2)
    print("\nMATRICE A")
    VisualizzaMatrice(matrice1)
    print("\nMATRICE B")
    VisualizzaMatrice(matrice2)

    matPro = ProdottoMatrici(matrice1, matrice2)
    print("\nMATRICE C = AB")
    VisualizzaMatrice(matPro)

main()
