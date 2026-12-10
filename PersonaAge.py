class Persona:
    def __init__(self, nome, cognome, tel, cell):
        self.__nome = nome
        self.__cognome = cognome
        self.__tel = tel
        self.__cell = cell

    def SetNome(self, nome):
        self.__nome = nome

    def SetCognome(self, cognome):
        self.__cognome = cognome

    def SetTel(self, tel):
        self.__tel = tel

    def SetCell(self, cell):
        self.__cell = cell
    
    def GetNome(self):
        return self.__nome

    def GetCognome(self):
        return self.__cognome

    def GetTel(self):
        return self.__tel

    def GetCell(self):
        return self.__cell

    def __str__(self):
        return "Nome: " + self.__nome + "\nCognome: " + self.__cognome +\
            "\nTel: " + self.__tel + "\nCell: " + self.__cell + "\n" 

    def GetAllInfo(self):
        return self.__nome + "," + self.__cognome + "," + self.__tel + \
            "," + self.__cell 
