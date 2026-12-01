def VisualizzaMatrice(m):
    righe = len(m)
    colonne = len(m[0])

    for i in range(righe):
        for j in range(colonne):
            print(m[i][j], end="\t")
        print("")


def CaricaMatriceGirella(n):
    mat = [0]*n
    for i in range(n):
        riga =  [0]*n
        mat[i] = riga

    ic = n // 2
    jc = n // 2
    mat[ic][jc] = 1

    prog = 2
    k = 2

    while n // 2 - k + 1 >= 0:
        
        for i in range(ic + k - 2, ic - k, -1):
            mat[i][jc - k + 1] = prog
            prog += 1
            
        for j in range(jc - k + 2, jc + k):
            mat[ic - k + 1][j] = prog
            prog += 1

        for i in range(ic - k + 2, ic + k):
            mat[i][jc + k - 1] = prog
            prog += 1

        for j in range(jc + k - 2, jc - k, -1):
            mat[ic + k - 1][j] = prog
            prog += 1

        k += 1
    return mat


        
def main():
    print("\nGIRELLA DI NUMERI\n")
    n = 0
    while n % 2 == 0:
        n = int(input("Inserire numero di righe//colonne della matrice quadrata :"))
    matx = CaricaMatriceGirella(n)
    VisualizzaMatrice(matx)

main()
