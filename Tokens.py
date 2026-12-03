def CaricaTesto(filename):
    file = open(filename, 'r')

    testo = ""
    for r in file:
        testo += r

    file.close()
    return testo

def NormalizzaTesto(testo):
    testo = testo.lower()

    punteggiatura = "''" + '-:[](),;!?/\n\t"'
    for p in punteggiatura:
        testo = testo.replace(p, " ")

    return testo

def TokenizzaeMisura(testo):
    frasi = testo.split(". ")
    numeroFrasi = len(frasi)

    lunFrasi = 0
    numToken = 0
    dToken = {}

    for frase in frasi:
        frase = frase.strip()
        lunFrasi += len(frase)
        
        lToken = frase.split()
        for token in lToken:
            if token not in dToken:
                dToken[token] = [1, 0.0]
            else:
                dToken[token][0] += 1
            numToken += 1

    for token in dToken:
        dToken[token][1] = dToken[token][0] / float(numToken)

    return numeroFrasi, numToken, lunFrasi/numeroFrasi, dToken

def PrintMisure(numFrasi, numToken, lmediaFrasi, dToken):
    V=len(dToken)
    print("Numero di frasi: ", numFrasi)
    print("Lunghezza media delle frasi: %0.6f" % lmediaFrasi)
    print("Lunghezza in parole N: ", numToken)
    print("Grandezza del vocabolario V: ", V)
    print("Ricchezza lessicale V/N: %0.6f" % (V/numToken))

    lista = []
    for token in dToken:
        freqA = int(dToken[token][0])
        freqR = dToken[token][1]
        lista =  lista + [(freqA, token, freqR)]

    lista.sort(reverse = True)
    print("{:^30}".format("Token"),\
          "{:^4}".format("fa"),\
          "{:^8}".format("fr"),\
          "{:^4}".format("len"),sep="")
    
    for e in lista:
        print("{:<30}".format(e[1]),\
              "{:^4}".format(e[0]),\
              "{:^0.6f}".format(e[2]),\
              "{:^4}".format(len(e[1])),sep="")

    
def main():
    filename = input("Nome del file di testo: ")
    testo = CaricaTesto(filename)

    testo = NormalizzaTesto(testo)

    numFrasi, numToken, lmediaFrasi, dToken = TokenizzaeMisura(testo)
    
    PrintMisure(numFrasi, numToken, lmediaFrasi, dToken)
    print("Terminato")

main()
