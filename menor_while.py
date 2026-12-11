def menor_while(lista):
    menor = lista[0]
    i = 1
    print(menor)

    while i < len(lista):
        if lista[i] < menor:
            menor = lista[i]
            print(menor)

        i = i + 1
        print(i)

    return menor

numeros = [10, 5, 2, 15, 3,-15]

menor_numero = menor_while(numeros)
print(menor_numero)