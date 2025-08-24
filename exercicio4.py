#Tabuada

numero = int(input('Informe um número: '))
contador = 1

while contador <= 10:
    tabuada= contador*numero
    print(f'Seu número é {numero} x {contador}:',tabuada)
    contador+=1