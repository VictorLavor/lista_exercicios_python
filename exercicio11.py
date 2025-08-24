# Calculando média e aprovação

#Inserindo os dados
nota1 = float(input("Digite sua primeira nota: "))
nota2 = float(input("Digite sua segunda nota: "))

#Calculando a média
media = (nota1+nota2)/2

#Condicional para aprovação
if media < 7 and  media >= 3:
    print(f'Sua média foi {media:.1f}, portanto você está em Recuperação')
elif media >= 7:
    print(f'Sua média foi {media:.1f}, portanto você está Aprovado')
else:
    print(f'Sua média foi {media:.1f}, portanto você está Reprovado')