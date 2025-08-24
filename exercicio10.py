# Verificando o maior número
num1 = int(input('Coloque o 1 número: '))
num2 = int(input('Coloque o 2 número: '))
num3 = int(input('Coloque o 3 número: '))

if num1>num2 and num1>num3:
    print(num1)
elif num2>num1 and num2>num3:
    print(num2)
else:
    print(num3)

#Ordem do maior pro menor


if num1 > num2 > num3:
    print(f'A ordem dos números é: {num1},{num2},{num3}')
elif num2 > num1 > num3:
    print(f'A ordem dos números é: {num2},{num1},{num3}')
elif num3 > num1 > num2:
    print(f'A ordem dos números é: {num3},{num1},{num2}')
elif num3 > num2 > num1:
    print(f'A ordem dos números é: {num3},{num2},{num1}')
elif num2 > num3 > num1:
    print(f'A ordem dos números é: {num2},{num3},{num1}')
elif num1 > num3 > num2:
    print(f'A ordem dos números é: {num1},{num3},{num2}')