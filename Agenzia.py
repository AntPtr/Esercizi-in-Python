import PersonaAge

class Casa:
    def __init__(self, codice, prezzo, numVani, mq, ascensore, condominio, garage, indi, cap, comune, pv, prop):
        self.__codice = codice
        self.__prezzo = prezzo
        self.__numVani = numVani
        self.__mq = mq
        self.__ascesore = ascensore
        self.__condominio = condominio
        self.__garage = garage
        self.__indirizzo = indi
        self.__cap = cap
        self.__comune = comune
        self.__provincia = pv
        self.__proprietario = prop

    def SetPrezzo(self, prezzo):
        self.__prezzo = prezzo
        
    def SetNumVani(self, numVani):
        self.__numVani = numVani
        
    def SetMq(self, mq):
        self.__mq = mq
        
    def SetAscensore(self, ascensore):
        self.__ascensore = ascensore
        
    def SetCondominio(self, condominio):
        self.__condominio = condominio

    def SetGarage(self, garage):
        self.__garage = garage
        
    def GetCodice(self):
        return self.__codice
        
    def GetPrezzo(self):
        return self.__numVani
        
    def GetMq(self):
        retrun self.__mq

    def GetAscensore(self):
        return self.__ascensore

    def GetCondominio(self):
        return self.__condominio

    def GetGarage(self):
        return self.__garage

    def __str__(self):
        return "Codice: "+self.__codice+"\n\tPrezzo: "+str(format(self.__prezzo,".2f"))+\
            "  \n\tN. vani: "+str(self.__numVani)+"\n\tMetri quadri: "+str(self.__mq)+\
            "\n\tAscensore: "+self.__ascensore+"\n\tCondominio: "+self.__condominio+\
            "\n\tGarage: "+self.__garage+"\n\tIndirizzo: "+self.__indirizzo+\
            "\n\tCAP: "+self.__cap+"\n\tComune: "+self.__comune+"\n\tProvincia: "+self.__provincia+\
            "\n\t-PROPRIETARIO-\n\t"+self.__proprietario.getAllInfo()
    
    def GetAllInfo(self):
        return self.__codice+","+str(format(self.__prezzo,".2f"))+","+str(self.__numVani)+\
            ","+str(self.__mq)+","+self.__ascensore+","+self.__condominio+","+self.__garage+\
            ","+self.__indirizzo+","+self.__cap+","+self.__comune+","+self.__provincia+\
            ","+self.__proprietario.getAllInfo()

def SalvaCase(di):
    csv = open(NOME_FILE, 'w')
    chiavi = di.keys()

    for chiave in chiavi:
        riga = di[chiave].GetAllInfo()
        csv.write(riga + '\n')

    csv.close()

def CaricaCase(di):
    try:
        csv = open(NOME_FILE, 'r')
        for riga in csv:
            lineInfo = riga.rstrip('/n').split(',')
            p = PersonaAge.Persona(lineInfo[11], lineInfo[12], lineInfo[13], lineInfo[14])
            c = Casa(line_info[0], float(line_info[1]),\
                     int(line_info[2]), float(line_info[3]),\
                     line_info[4], line_info[5], line_info[6],\
                     line_info[7],line_info[8],line_info[9],\
                     line_info[10], p)
            d[lineInfo[0]] = 0
        csv.close()
        print("\t>>> " + str(len(d)) + " CASE in gestione <<<")
    except FileNotFoundError:
        print("\t>>>Nessuna casa in gestione<<<")

    except Exception as errore:
        print("\tERRORE: " + errore)

def DisplayMenu():
    print()
    print("MENU")
    print("1) Inserire una nuova casa da gestire")
    print("2) Eliminare una casa in gestione")
    print("3) Cerca case per prezzo")
    print("4) Stampare a schermo tutte le case in gestione")
    print("5) Terminare il programma")
    print()

def ChiediNumero(prompt, tipo):
    valido = False
    while not valido:
        try:
            if tipo == 'float':
                n = float(input(prompt))
            else:
                n = int(input(prompt))
            Valido = True
        except:
            print("\tERRORE! Il valore inserito non è valido")
    return n

def ChiediSN(prompt):
    valido = False
    while not valido:
        s = (input(prompt)).upper()
        if s in ['S', 'N']:
            valido = True
    return s

def ChiediCap():
    cifreValidate = 0
    cifre = '0123456789'
    while cifreValidate != 5:
        s = input("Il CAP della casa(cinque cifre): ")
        for c in s:
            if c in cifre:
                cifreValidate += 1

        if len(s) != 5 or cifreValidate != 5:
             print("\tERRORE! Il valore inserito non è valido")
    return s

def ChiediSiglaPv():
    valida = False
    while not valida:
        s = (input("Il codice della provincia e :")).upper()
        if s in siglePv:
            valida = True
        else:
            print("\tERRORE! La sigla inserita non è valida")
    return s

def ChiediMinMax():
    prezzoMin = ChiediNumero("Inserire il prezzo minimo: ", "float")
    prezzoMax = ChiediNumero("Inserire il prezzo massimo: ", "float")
    prezzoMin = min(prezzoMin, prezzoMax)
    prezzoMax = max(prezzoMin, prezzoMax)
    return PrezzoMin, PrezzoMax

def ChiediInfoCasa(cod):
    try:
        #Informazioni del proprietario: dati tipo stringa generica
        nome = input("Nome del proprietario? ")
        cognome = input("Cognome del proprietario? ")
        t = input("Il numero di telefono fisso? ")
        c = input("Il numero di cellulare? ")
        p = PersonaAge.Persona(nome, cognome, t, c)
        #Richiesta dati di tipo numerico
        prezzo = ChiediNumero("Inserire il prezzo della casa: ", "float")
        numVani = ChiediNumero("Inserire il numero dei vani della casa: ", "int")
        mq = ChiediNumero("Inserire i metri quadri della casa: ", "float")

        #Richiesta dati di tipo [S/N]
        ascensore = ChiediSN("La casa dispone di ascensore [S/N]? ")
        condominio = ChiediSN("La casa è inserita in un condominio [S/N]? ")
        garage = ChiediSN("La casa dispone di un garage [S/N]? ")
        #Richiesta del CAP
        cap = ChiediCap()

        #Richiesta dati tipo stringa generica
        indirizzo = input("Indirizzo della casa? ")
        comune = input("Il nome del comune è? ")
        pv = chiediSiglaPv()
        c = Casa(cod, prezzo, numVani, mq, ascensore, condominio, garage,\
                 indirizzo, cap, comune, pv, p)
        return c
    except Exception as err:
        print("ERRORE: ",err)
        return 1

#Costanti globali utilizzate
NOME_FILE = "case_in_gestione.csv"
AGGIUNGI_CASA = 1
CANCELLA_CASA = 2
CERCA_CASE = 3
CASE_IN_GESTIONE = 4
QUIT_CHOICE = 5
#Tabella/lista delle sigle di provincia
sigle_pv = [
 "AG","AL","AN","AO","AQ","AR","AP","AT","AV","BA",\
 "BT","BL","BN","BG","BI","BO","BZ","BS","BR","CA",\
 "CL","CB","CI","CE","CT","CZ","CH","CO","CS","CR",\
 "KR","CN","EN","FM","FE","FI","FG","FC","FR","GE",\
 "GO","GR","IM","IS","SP","LT","LE","LC","LI","LO",\
 "LU","MC","MN","MS","MT","VS","ME","MI","MO","MB",\
 "NA","NO","NU","OG","OT","OR","PD","PA","PR","PV",\
 "PG","PU","PE","PC","PI","PT","PN","PZ","PO","RG",\
 "RA","RC","RE","RI","RN","Roma","RO","SA","SS","SV",\
 "SI","SR","SO","TA","TE","TR","TO","TP","TN","TV",\
 "TS","UD","VA","VE","VB","VC","VR","VV","VI","VT"]

def main():
    agenzia = dict()
    CaricaCase(agenzia)
    modifica = False
    scelta = 0
    while scelta != 5:
        DisplayMenu()
        scelta = int(input("Inserire la scalta: "))
        if scelta == AGGIUNGI_CASA:
            codice = (input("Inserire codice univoco della casa: ")).upper()
            if codice not in agenzia:
                casa = ChiediInfoCasa(codice)
                if casa != 1:
                    agenzia[codice] = casa
                    modifica = True
            else:
                print("Codice casa gia presente")

        elif scelta == CANCELLA_CASA:
            codice = (input("Inserire codice univoco della casa da eliminare: ")).upper()
            if codice in agenzia:
                del agenzia[codice]
                modifica = True
                print("La casa cod "+codice+" e stata cancellata")
            else:
                print("Codice non presente")
            print()

        elif scelta == CERCA_CASE:
            if len(agenzia) == 0:
                print("Nessuna casa in gestione")
            else:
                prezzoMin, prezzoMax = ChiediMinMax()
                numCase = 0
                for key in agenzia:
                    if agenzia[key].GetPrezzo() >= prezzoMin and agenzia[key].GetPrezzo() <= prezzoMax:
                        numCase += 1
                        print(agenzia[key])
                        print()

                if numCase == 0:
                    print("Non ci sono case nella fascia " + str(prezzoMin) + " " + str(prezzoMax))

        elif scelta == CASE_IN_GESTIONE:
            print()
            if len(agenzia) == 0:
                print("Nessuna casa in gestione")
            else:
                for key in agenzia:
                    print(agenzia[key])
                    print
        elif scelta != QUIT_CHOICE:
            print("Errore: scelta non valida")

    if len(agenzia) > 0 and modifica == True:
        print("Salvataggio case in gestione....")
        SalvaCase(agenzia)
    print("PROGRAMMA TERMINATO")
