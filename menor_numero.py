def menor_numero(lista):
    menor = lista[0]

    for numero in lista:
        if numero < menor:
            menor = numero

    return menor

numeros = [10, 5, 8, 2, 15, 3,15,-47]

print(menor_numero(numeros))