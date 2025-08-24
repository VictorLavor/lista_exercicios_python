"""""
# Exercício 1 ( Par ou Impar)

numero = int(input('Digite um número: '))

if numero % 2 == 0:
    print(f'Seu número é {numero} ele é Par')
else:
    print(f'Seu número é {numero} ele é Ímpar')


 # Exercício 2 (Classificação de idade)

idade = int(input('Informe sua idade: '))

if idade <= 17 and idade >= 12:
    print(f'Sua idade é {idade}, vc é Adolescente')
elif idade >= 18:
    print(f'Sua idade é {idade}, vc é Adulto')
else:
    print(f'Sua idade é {idade}, vc é Criança')


#Exercício 3 (Contagem 1 a 5)

listas = [1,2,3,4,5]

for lista in listas:
    print(f'Os número são: {lista}')


#Exercício 4 (Tabuada)

numero = int(input('Informe um número: '))
contador = 1

while contador <= 10:
    tabuada= contador*numero
    print(f'Seu número é {numero}:',tabuada)
    contador+=1


#Exercício 5 (Contagem Regressiva)

contador = 5

while contador >= 1:
    print(contador)
    contador-=1

#Exercício 6

def soma(num1,num2):
      return num1+num2  

num1 = int(input('Coloque o 1º número: '))
num2 = int(input('Coloque o 2º número: '))
        
print('A soma dos dois número é:',soma(num1,num2))


#Exercício 7

lista = ['a','e','i','o','u']
letra = input('Escreva uma letra: ')

if letra in lista:
    print('Essa é uma vogal')
else:
        print('Essa é uma conçoante') 
        

"""""
#Exercício 8
texto = input('Escreva um texto: ')
tamanho_texto = len(texto)

print(tamanho_texto)

"""""
#Exercício 10 (ordem do maior pro menor)

num1 = int(input('Coloque o 1 número: '))
num2 = int(input('Coloque o 2 número: '))
num3 = int(input('Coloque o 3 número: '))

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

#Exercício 10 (O maior)
num1 = int(input('Coloque o 1 número: '))
num2 = int(input('Coloque o 2 número: '))
num3 = int(input('Coloque o 3 número: '))

if num1>num2 and num1>num3:
    print(num1)
elif num2>num1 and num2>num3:
    print(num2)
else:
    print(num3)
"""

