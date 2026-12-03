import itertools
import datetime
from datetime import time
#jauna klases ziedi
class Ziedi:
    Ziedu_kategorija = ""
    Ziedu_nosaukums = ""
    Ziedu_krasa = ""
    Ziedu_cena = 0

    id_iter = itertools.count()

    def __init__(self,
                zied_kat=None,
                zied_nos=None,
                zied_kr=None,
                zied_cena=10):
        self.Ziedu_id = next(self.id_iter) + 1
        self.Ziedu_kategorija= zied_kat
        self.Ziedu_nosaukums = zied_nos
        self.Ziedu_krasa = zied_kr
        self.Ziedu_cena = zied_cena
        

    def Ziedu_info_print(self):
        print("Ziedu kategorija: " + str(self.Ziedu_kategorija))
        print("Ziedu nosaukums: " + str(self.Ziedu_nosaukums))
        print("Ziedu_krāsa: " + str(self.Ziedu_krasa))
        print("Ziedu cena: " + str(self.Ziedu_cena))


        
#otra klase
class Klients:
    Klienta_vaards = ""
    Klienta_uzvaards = ""
    Klienta_PK = ""
    Klienta_tel_numurs = 0

    id_iter_kl = itertools.count()

    def __init__(self, _vaards, _uzvaards, _pk, _tel_numurs):
        self.Klienta_id = next(self.id_iter_kl) + 1
        self.Klienta_vaards = _vaards
        self.Klienta_uzvaards = _uzvaards
        self.Klienta_Pk = _pk
        self.Klienta_tel_numurs = _tel_numurs


    def Klienta_info_print(self):
        print("Klienta vārds: " + str(self.Klienta_vaards))
        print("Klienta uzvārds: " + str(self.Klienta_uzvaards))
        print("Klienta personas kods: " + str(self.Klienta_Pk))
        print("Klienta telefona numurs: " + str(self.Klienta_tel_numurs))

#trešā klase
class Darbinieks:
    Darbinieka_vaards = ""
    Darbinieka_uzvaards = ""
    Darbinieka_PK = ""
    Darbinieka_tel_numurs = 0

    id_iter_kl = itertools.count()
#piešķiram katram objektam nepieciešamas vertibas
    def __init__(self, _vaards, _uzvaards, _pk, _tel_numurs):
        self.Darbinieka_id = next(self.id_iter_kl) + 1
        self.Darbinieka_vaards = _vaards
        self.Darbinieka_uzvaards = _uzvaards
        self.Darbinieka_Pk = _pk
        self.Darbinieka_tel_numurs = _tel_numurs


    def Darbinieka_info_print(self):
        print("Darbinieka vārds: " + str(self.Darbinieka_vaards))
        print("Darbinieka uzvārds: " + str(self.Darbinieka_uzvaards))
        print("Darbinieka personas kods: " + str(self.Darbinieka_Pk))
        print("Darbinieka telefona numurs: " + str(self.Darbinieka_tel_numurs))





"""
#info izvade
zied.Ziedu_info_print()
klients.Klienta_info_print()
darbinieks.Darbinieka_info_print()
zied1.Ziedu_info_print()
zied2.Ziedu_info_print()
zied3.Ziedu_info_print()
klients1.Klienta_info_print()
klients2.Klienta_info_print()
darbinieks1.Darbinieka_info_print()
darbinieks1.Darbinieka_info_print()"""
#datums un laiks
current_datetime = datetime.datetime.now()
print("Pašreizējais datums un laiks:", current_datetime)



while True:
    print("Ierakstiet: \nK-ievadati par klientu, \nZ-informācija par ziediem, \nD-informācija par darbiniekiem \nQ-iziet no programmas")
    print("_"*37)
    izvele=input("Jūsu izvēle: ").lower()
    if izvele=="k":
        vards=input("Klienta vārds:")
        uzvards=input("Klienta uzvārds:")
        pk=int(input("Klienta personas kods:"))
        tel_num=int(input("Klienta telefona numurs:"))
        klients=Klients(vards, uzvards, pk, tel_num)
        #klients1 = Klients("Aija", "Zālīte", "190490-11490", "27495004")
        #klients2 = Klients("Anna", "Ozole", "300206-33920", "29107839")
    elif izvele=="a":
        klients.Klienta_info_print()
    
    elif izvele=="z":
        #datu ievade
        ziedi=input("Ziedu nosaukums:")
        krasa=input("Ziedu krāsa:")
        cena=int(input("Ziedu cena:"))
        zied=Ziedi(ziedi, krasa, cena)
        #zied1 = Ziedi("Tulpes", "Dzeltenās", "34")
        #zied2 = Ziedi("Rozes", "Sarkanās", "36")
        #zied3 = Ziedi("Lilijas", "Rozās", "38")
    elif izvele=="v":
            zied.Ziedu_info_print()


        #kopeja_cena = (zied1.Ziedu_cena + zied2.Ziedu_cena + zied3.Ziedu_cena())
        
        #print("Kopēja ziedu cena ir:", kopeja_cena)
    elif izvele=="d":
        skaits=int(input("Cik darbinieku:"))
        for sakits in range (skaits):
            vards=input("Darbinieka vārds:")
            uzvards=input("Darbinieka uzvārds:")
            pk=int(input("Darbinieka personas kods:"))
            tel_num=int(input("Darbinieka telefona numurs:"))
        darbinieks=Darbinieks(vards, uzvards, pk, tel_num)
        #darbinieks1 = Darbinieks("Rita", "Valodze", "190490-41890", "29387105")
        #darbinieks2 = Darbinieks("Ksenija", "Līka", "300206-76930", "28540385")
    elif izvele=="x":
        darbinieks.Darbinieka_info_print()

    elif izvele=="q":
        break
    else:
        print("Nepareizi ierakstīti dati")



"""
#zied.Ziedu_info_print()

#darbinieks.Darbinieka_info_print()
zied1.Ziedu_info_print()
zied2.Ziedu_info_print()
zied3.Ziedu_info_print()
klients1.Klienta_info_print()
klients2.Klienta_info_print()
darbinieks1.Darbinieka_info_print()
darbinieks1.Darbinieka_info_print()"""