class Frazione:
    def __init__(self, num, den):
        if num*den < 0:
            self.__num = -abs(num)
        else:
            self.__num = abs(num)
        self.__den = abs(den)

    def __str__(self):
        return(str(self.__num) + "/" + str(self.__den))

    def MCD(self, x, y):
        if y == 0:
            mcd = x
        else:
            while x % y != 0:
                resto = x % y
                x = y
                y = resto
            mcd = y
        return mcd

    def CalcolaVal(self):
        return float(self.__num, / self.__den)

    def Semplifica(self):
        a = abs(self.__num)
        b = abs(self.__den)
        x = max(a, b)
        y = min(a, b)
        mcd = self.__MCD(x, y)
        result = Frazione(int(self.__num / mcd), int(self.__den / mcd))
        return result

    def Somma(self, fr2):
        fr3 = Frazione(self.__num*fr2.__den + fr2.__num*self.__den, self.__den*fr2.__den)
        return fr3.semplifica()

    def Sottrai(self, fr2):
        fr3 = Frazione(self.__num*fr2.__den - fr2.__num*self.__den, self.__den*fr2.__den)
        return fr3.semplifica()

    def Moltiplica(self, fr2):
        fr3 = Frazione(self.__num*fr2.__num, self.__den*num2.__den)
        return fr3.semplifica()

    def Dividi(self, fr2):
        fr3 = Frazione(self.__num*fr2.__den, fr2.__num*self.__den)
        return fr3.semplifica()

    
        
