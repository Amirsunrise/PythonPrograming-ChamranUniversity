import math

class Shekl:

    def Masahat(self):
        pass

    def Mohit(self):
        pass

    def Mamayesh(self):
        pass
    
class Moraba(Shekl):

    def __init__(self, size):
        self.size = size

    def Masahat(self):
        return self.size ** 2

    def Mohit(self):
        return 4 * self.size

    def Namayesh(self):
        print("\n")
        for i in range(self.size):
            print("* " * self.size)

class Mostatil(Shekl):

    def __init__(self, tol, arz):
        self.tol = tol
        self.arz = arz

    def Masahat(self):
        return self.arz * self.tol

    def Mohit(self):
        return 2 * (self.arz + self.tol)

    def Namayesh(self):
        print("\n")
        for i in range(self.tol):
            print("* " * self.arz)

class Mosalas(Shekl):

    def __init__(self, size):
        self.size = size

    def Masahat(self):
        return (self.size ** 2) / 2

    def Mohit(self):
        return self.size + 2 * math.sqrt(
            self.size ** 2 + (self.size / 2) ** 2
        )

    def Namayesh(self):
        print("\n")
        for i in range(1, self.size + 1):
            print("* " * i)

print("1. Moraba")
print("2. Mostatil")
print("3. Mosalas")

choice = input("\nShekl Mored Nazar? (1-3): ")

if choice == "1":

    size = int(input("Size? "))
    Shekl = Moraba(size)

elif choice == "2":

    tol = int(input("tol? "))
    arz = int(input("arz? "))
    Shekl = Mostatil(tol, arz)

elif choice == "3":

    size = int(input("size? "))
    Shekl = Mosalas(size)

else:
    print("Bayad Bein 1 ta 3 entekhab mikardi!")
    exit()

Shekl.Namayesh()

print("\nMasahat:", Shekl.Masahat())
print("Mohit:", Shekl.Mohit())
