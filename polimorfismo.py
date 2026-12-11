class Animal:
   # def __init__(self, nome):
    #    self.nome = nome

    def emitir_som(self):
        print("O animal está emitindo um som feroz")

class Cachorro(Animal):
    def emitir_som(self):
        print("au au au au!")

class Gato(Animal):
    def emitir_som(self):
        print("Miau Miau Miau Miau!")


class Papagaio(Animal):
    def emitir_som(self):
        print("Fecha a porrrrrtaaaaaaa!")

DrDolittle = [Cachorro(), Gato(), Papagaio()]

for animal in DrDolittle:
    animal.emitir_som()