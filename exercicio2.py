 #Classificação de idade

idade = int(input('Informe sua idade: '))

if idade <= 17 and idade >= 12:
    print(f'Sua idade é {idade} anos, vc é Adolescente')
elif idade >= 18:
    print(f'Sua idade é {idade} anos, vc é Adulto')
else:
    print(f'Sua idade é {idade} anos, vc é Criança')