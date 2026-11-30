import random

def CaricaMatrice():
    righe = int(input("Inserire il numero di righe: "))
    colonne = int(input("Inserire il numero di colonne: "))
    m = [0]*righe
    for i in range(righe):
        r = [0]*colonne
        m[i] = r
    for i in range(righe):
        for j in range(colonne):
            m[i][j] = random.randint(1, 20)
    return m

def ProdottoScalare(matrice, scalare):
    righe = len(matrice)
    colonne = len(matrice[0])

    for i in range(righe):
        for j in range(colonne):
            matrice[i][j] = matrice[i][j]*scalare
    return matrice
    

def VisualizzaMatrice(m):
    righe = len(m)
    colonne = len(m[0])

    for i in range(righe):
        for j in range(colonne):
            print(m[i][j], end="\t")
        print("")

def main():
    print("PRODOTTO SCALRE MATRICE")
    matrice = CaricaMatrice()
    VisualizzaMatrice(matrice)
    scalare = int(input("Inserire il numero per prodotto scalare: "))
    matrice = ProdottoScalare(matrice, scalare)
    VisualizzaMatrice(matrice)

main()
