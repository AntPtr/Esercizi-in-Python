def RicercaBinaria(v, num):
    leng = len(v)
    low = 0
    up = leng - 1
    if num < v[low] or num > v[up]:
        return -1
    else:
        while low <= up:
            m = (low + up) // 2
            if v[m] == num:
                return m
            if num > v[m]:
                low = m + 1
            else:
                up = m - 1
    return -1

def main():
    print("RICERCA BINARIA IN LISTA ORDINATA")
    v = [3, 7, 12, 15, 19, 24, 28, 33, 41, 46, 52]

    r = 's'
    while r == 's' or r == 'S':
        x = int(input("Inserire il numero da ricercare: "))
        i = RicercaBinaria(v, x)
        if i != -1:
            print("Il numero", x, "e stato trovato in posizione",i)
        else:
            print("Numero non trovato")
        r = input("Vuoi cercare un altro numero? (S/N): ")

main()
