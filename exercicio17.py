#Palíndromo

texto = input('Digite o texto ou palavra: ')
def palindromo(texto):
    texto = texto.replace(" ", "").lower() #remove os espaços ou vazio
    return texto == texto[::-1]

print(palindromo(texto))