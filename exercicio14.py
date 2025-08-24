def num_primo(num1):
    if num1 < 2:
        print('Este número não é primo.')
        return
    for i in range(2,num1):
        if num1 % i == 0:
            print('Este número não é primo.')
            break
    else:
        print('Este número é primo')

num1 = int(input("Digite um número: "))
num_primo(num1)
