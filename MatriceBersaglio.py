def VisualizzaMatrice(m):
    righe = len(m)
    colonne = len(m[0])

    for i in range(righe):
        for j in range(colonne):
            print(m[i][j], end="\t")
        print("")

def CaricaMatriceBersaglio(n):
    m = [0]*n
    for i in range(n):
        riga = [0]*n
        m[i] = riga
        
    b = [False]*n
    for i in range(n):
        riga = [False]*n
        b[i] = riga

    i = n // 2
    j = n // 2
    m[i][j] = 1
    b[i][j] = True

    k = 2
    while n//2 - k + 1 >= 0:
        for i in range(n//2 - k + 1, n//2 + k):
            for j in range(n//2 - k + 1, n//2 + k):
                if not(b[i][j]):
                    m[i][j] = k
                    b[i][j] = True
        k += 1

    return m


def main():
    print("\nMATRICE BERSAGLIO\n")
    n = 0
    while n % 2 == 0:
        n = int(input("Inserire numero di righe//colonne matrice quadrata :"))
    matrice = CaricaMatriceBersaglio(n)
    VisualizzaMatrice(matrice)

main()
