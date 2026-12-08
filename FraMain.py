import Frazione as Frz

def ChiediNum(prompt):
    valido = False
    while not valido:
        try:
            num = int(input(prompt))
            valido = True
        except:
            print("\tERRORE valore non valido")
    return num

def ChiediDen(prompt):
    den = 0
    while den == 0:
        try:
            den = int(input(prompt))
        except:
            print("\tERRORE valore non valido")

    return den

def VisualizzaMenu(): 
    print("\n\tMENU") 
    print("1. Calcola valore di una frazione") 
    print("2. Semplifica una frazione") 
    print("3. Calcola la somma tra due frazioni") 
    print("4. Calcola la differenza tra due frazioni") 
    print("5. Calcola la moltiplicazione tra due frazioni") 
    print("6. Calcola la divisione tra due frazioni") 
    print("7. Termina il test")

#Costanti globali per gestire le opzioni del MENU 
VALORE = 1 
SEMPLIFICA = 2 
SOMMA = 3 
SOTTRAI = 4 
MOLTIPLICA = 5 
DIVIDI = 6 
TERMINA = 7

def main(): 
    opzione = 0 
 
    while opzione != TERMINA: 
        VisualizzaMenu() 
        opzione = int(input("\nSeleziona una delle opzioni proposte (17):\t")) 
        if opzione == VALORE: 
            f1_n = ChiediNum("Numeratore della frazione: ") 
            f1_d = ChiediDen("Denominatore della frazione [!=0]: ") 
            v = (Frz.Frazione(f1_n, f1_d)).CalcolaVal() 
            print("\t>> il valore della frazione è: ", format(v, ",.3f")) 
        elif opzione == SEMPLIFICA: 
            f1_n = ChiediNum("Numeratore della frazione: ") 
            f1_d = ChiediDen("Denominatore della frazione [!=0]: ") 
            f = (Frz.Frazione(f1_n, f1_d)).Semplifica() 
            print("\t>> La frazione ridotta ai minimi termini è: ", f) 
        elif opzione in [SOMMA, SOTTRAI, MOLTIPLICA, DIVIDI]: 
            f1_n = ChiediNum("Numeratore della frazione: ") 
            f1_d = ChiediDen("Denominatore della frazione [!=0]: ") 
            f2_n = ChiediNum("Numeratore della frazione: ") 
            f2_d = ChiediDen("Denominatore della frazione [!=0]: ") 
            f1 = Frz.Frazione(f1_n, f1_d) 
            f2 = Frz.Frazione(f2_n, f2_d) 
            if opzione == SOMMA: 
                f = f1.Somma(f2) 
            elif opzione == SOTTRAI: 
                f = f1.Sottrai(f2) 
            elif opzione == MOLTIPLICA: 
                f = f1.Moltiplica(f2) 
            elif opzione == DIVIDI: 
                f = f1.Dividi(f2) 
                print("\t>> La frazione risultato è: ", f) 
            elif opzione == TERMINA: 
                print("Esecuzione terminata come richiesto!") 
            else: 
                print("ATTENZIONE, l'opzione non è prevista!") 
                
main()
