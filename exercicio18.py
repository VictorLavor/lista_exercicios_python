frase = input('Digite seu texto: ')
print('Sua frase foi: ',frase)

palavra_antiga = input('Digite qual palavra quer substituir: ')
palavra_nova = input('Digite a nova palavra que quer colocar: ')

nova_frase = frase.replace(palavra_antiga,palavra_nova)

print('Sua nova frase é: ', nova_frase)