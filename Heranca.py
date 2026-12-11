class Animal:
    def __init__(self, nome):
        self.nome = nome

    def comer(self):
        print(f"{self.nome} está se alimentando")

class Cachorro(Animal):
    def latir(self):
        print("au au")

class Gato(Animal):
    def miar(self):
        print("Miau!")

cachorro = Cachorro("Pluto")
gato = Gato("Tomas")

cachorro.comer()
cachorro.latir()

gato.comer()
gato.miar()


