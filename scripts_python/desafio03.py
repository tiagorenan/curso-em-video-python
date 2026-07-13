print('====================Desafio 03========================')

print('Desafio proposto: Crie um script Python que leia dois números e tente mostrar a soma entre eles \n')
print('Desafio aprimorado: Criei um script que explica como funciona uma equação do 1º Grau \n')

# Adicionado um espaço após a interrogação para o input não ficar colado
nome = input('Olá, como você se chama? ') 

# Corrigido o /n para \n no final da string
print(f'\nBem vindo {nome}, vamos aprender como resolver uma equação do 1º Grau. \nPrimeiramente você precisa entender que equação é uma IGUALDADE matemática que possui, pelo menos, uma letra (chamada de incógnita) que representa um valor desconhecido.\n')
print(f'{nome}, pense nela como uma balança de dois pratos em perfeito equilíbrio: o que está do lado esquerdo do sinal de igual (=) tem exatamente o mesmo valor do que está do lado direito.')
print('Exemplo: x + 5 = 9 (é uma equação porque tem a igualdade e a incógnita x).\n')

print('Vamos montar uma equação juntos?')
valor_p = int(input('p + x = 20  -> me dê um número inteiro para substituir o p: '))

print(f'\nMuito bem, {nome}. A nossa equação ficou assim: {valor_p} + x = 20. \nx será a nossa Incógnita. Vamos resolver essa equação?\n')
valor_x = 20 - valor_p

print('Como foi dito antes, a equação é como se fosse uma balança, então o que é retirado ou acrescentado de um lado, assim será feito também do outro.')
print(f'Sabemos que de um lado da balança temos {valor_p} + x e do outro temos 20.\n')
print(f'Sendo assim, subtraímos o valor {valor_p} do lado esquerdo da balança e, da mesma forma, subtraímos o mesmo valor do lado direito. Veja:')
print(f'{valor_p} - {valor_p} + x = 20 - {valor_p}')
print('Podemos simplificar para:')
print(f'x = 20 - {valor_p}')
print(f'Logo, o valor de x é {valor_x}!')