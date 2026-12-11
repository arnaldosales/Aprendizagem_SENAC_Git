class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

    def calcular_salario(self):
        return self.salario

    def apresentar(self):
        print(f"Funcionário: {self.nome}")
        print(f"Salário: R$ {self.calcular_salario():.2f}")


class Gerente(Funcionario):
    def __init__(self, nome, salario, bonus):
        super().__init__(nome, salario)
        self.bonus = bonus

    def calcular_salario(self):
        return self.salario + self.bonus


class Desenvolvedor(Funcionario):
    def __init__(self, nome, salario, horas_extras):
        super().__init__(nome, salario)
        self.horas_extras = horas_extras

    def calcular_salario(self):
        return self.salario + (self.horas_extras * 50)


# Criando os funcionários

funcionarios = [
    Gerente("Carlos", 5000, 2000),
    Desenvolvedor("Ana", 4000, 10),
    Funcionario("Pedro", 3000)
]

# Exibindo os dados

for funcionario in funcionarios:
    funcionario.apresentar()
    print("------