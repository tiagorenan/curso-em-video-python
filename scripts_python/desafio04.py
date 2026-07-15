print('================== Desafio 04 ====================\n') 
print('Faça um programa em Python que leia algo pelo teclado e mostre na tela o seu tipo primitivo \nE tire todas as informações possíveis sobre ele.\n')

print('Olá, tudo bem? Vamos praticar os métodos: isupper(), islower(), istitle(), isalnum(), isspace(), isalpha() e isnumeric()\n')
print('Usaremos a função input para ler o valor digitado. O input sempre retorna uma String (texto).\n'
      'Pense na String como uma "folha de papel". O que você digita é o "desenho" nessa folha.\n'
      'Os métodos .is...() servem para analisar O QUE está desenhado no papel, e não o papel em si!\n')

print('Atenção! Mesmo que você digite: 23, @, 23.5 ou "olá", o tipo inicial será sempre String.\n')

algo = input("Digite algo para analisarmos: ")

print('\n' + '-'*50)
print(f'Etapa 1: O "Recipiente" (O que o Python lê do teclado)')
print(f'O valor digitado foi: "{algo}"')
print(f'O tipo primitivo real da variável é: {type(algo)}')
print('  > Viu só? Como usamos input(), o Python guardou isso em uma caixa de Texto (str).')
print('-'*50)

print('Etapa 2: A "Análise do Conteúdo" (Olhando o que está escrito no papel)\n')

eh_decimal = '.' in algo and algo.replace('.', '', 1).isdigit()

if algo.isdigit() or algo.isnumeric():
    print('-> O conteúdo escrito é um Número Inteiro!')
    valor_convertido = int(algo)
    print(f'   Podemos convertê-lo com segurança para o tipo primitivo: {type(valor_convertido)}')
    print('Método usado: isnumeric() ou isdigit()')

elif eh_decimal:
    print('-> O conteúdo escrito é um Número Decimal (Real)!')
    valor_convertido = float(algo)
    print(f'   Podemos convertê-lo com segurança para o tipo primitivo: {type(valor_convertido)}')
    print('Método usado: replace() + isdigit()')

elif algo.isalpha():
    print('-> O conteúdo escrito é composto apenas por Letras!')
    if algo.isupper():
        print('   Está totalmente em MAIÚSCULAS.')
        print('Métodos usados: isalpha() + isupper()')
    elif algo.islower():
        print('   Está totalmente em minúsculas.')
        print('Método usado: isalpha() + islower()')
    elif algo.istitle():
        print('   Está Capitalizado (Apenas a primeira letra maiúscula).')
        print('Método usado: isalpha() + istitle()')

elif algo.isalnum():
    print('-> O conteúdo escrito é Alfanumérico (mistura letras e números, sem símbolos ou espaços).')
    print('Método usado: isalnum()')

elif algo.isspace():
    print('-> O conteúdo escrito possui apenas Espaços em branco!')
    print('Método usado: isspace()')

elif algo.isprintable():
    # Se não caiu em nenhum dos anteriores, mas é visível na tela (ex: "@#$_%")
    print('-> O conteúdo possui caracteres especiais ou símbolos imprimíveis.')
    print('Método usado: isprintable()')                                                                                                                                                                                                                                                                                                                                                                                                                    
else:
    print('-> O conteúdo possui caracteres não imprimíveis (como quebras de linha ou comandos ocultos).')

print('\n=================================================')
