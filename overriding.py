# Quando uma classe filha redefine um método que já existe na classe pai.
#Overriding 
class Funcionario:
    def calcular_bonus(self):
        return 500


class Gerente(Funcionario):
    def calcular_bonus(self):
        return 1500


class Desenvolvedor(Funcionario):
    def calcular_bonus(self):
        return 1000


funcionarios = [
    Gerente(),
    Desenvolvedor()
]

for funcionario in funcionarios:
    print(funcionario.calcular_bonus())