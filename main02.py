#1
class book():
    def __init__(self,mualif_chang,nom,narx):
        self.sotuvchi1 = mualif_chang
        self.nom1 = nom
        self.narx1 = narx
    def bok(self):
            return f"Sotuvchi: {self.sotuvchi1}, Nom: {self.nom1}, Narx: {self.narx1} so'm"
sotuvchi2 = book("Asadbek","Mehrobdan chayon",50.000)
print(sotuvchi2.bok())
#2
class person():
     def __init__(self,ismli,yoshli):
            self.ism = ismli
            self.yosh = yoshli
     def personn(self):
         return f"Ism: {self.ism}, Yosh: {self.yosh}"
self1 = person("Asadbek","14")
print(self1.personn())

#3
class reactangle():
     def __init__(self,chozma,baqaloqlik):
            self.chozma1 = chozma
            self.baqaloqlik1 = baqaloqlik
     def reactanglee(self):
         return f"Bashara: {self.chozma1*self.baqaloqlik1}"
self2 = reactangle(int(input("chozmani kiriting: ")),int(input("baqaloqlikni kiriting: ")))
print(self2.reactanglee())
#4
class mashina():
     def __init__(self):
         self.model = "Chevrolet Cobalt"
         self.yil = 2020
car1 = mashina()
print("Model:", car1.model)
print("Yil:", car1.yil)
#5
class car:
     def __init__(self):
         self.model = "Chevrolet Malibu xl"
         self.yil = 2020
class motosikl:
     def __init__(self):
         self.model = "Yamaha YZF R1"
         self.yil = 2023
car1 = car()
motosikl1 = motosikl()
print("Avtomobil:", car1.model, car1.yil)
print("Motosikl:", motosikl1.model, motosikl1.yil)