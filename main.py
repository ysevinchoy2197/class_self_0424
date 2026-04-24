#1-misol
class Salom:
    def hello(self):
        print("Salom")

    def how_are_you(self):
        self.hello()
        print("Qalaysiz?")

    def bye(self):
        self.how_are_you()
        print("Xayr!")


s = Salom()
s.bye()


#2-misol
class Sonlar:
    def bir(self):
        print(1)

    def ikki(self):
        self.bir()
        print(2)

    def uch(self):
        self.ikki()
        print(3)


son = Sonlar()
son.uch()

#3-misol
class Hayvon:
    def ovqat(self):
        print("Hayvon ovqat yeydi")

    def uxla(self):
        print("Hayvon uxlaydi")

    def yur(self):
        print("Hayvon yuradi")

hayvon = Hayvon()
hayvon.uxla()


#4-misol
class Talaba:
    def ism(self):
        print("Mening ismim Ali")

    def yosh(self):
        self.ism()
        print("Men 20 yoshdaman")

    def kurs(self):
        self.yosh()
        print("Men 2-kursman")

t = Talaba()
t.kurs()
