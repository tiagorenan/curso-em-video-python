from datetime import datetime

print('====================Desafio 02========================')

print('Desafio proposto: Crie um script que leia o dia, o mês e o ano de nascimento de uma pessoa e mostre uma mensagem com a data formatada \n')

print('Desafio aprimorado: Criei um script que além de formatar a data, se conecta com o sistema para descobrir a data atual em tempo real, calcula a idade exata da pessoa (validando se ela já fez aniversário no ano corrente) e, de bônus, mapeia e revela o signo do zodíaco! \n')
print('======================================================\n')

# Pega a data e hora atual do sistema 
data_atual = datetime.now()

# Extrai o dia, mês e o ano separadamente
dia_atual = data_atual.day
mes_atual = data_atual.month
ano_atual = data_atual.year

print(f'Hoje é o dia {dia_atual} do mês {mes_atual} de {ano_atual}.')
dia = int(input('Você completa ano em que dia do mês? '))
mes = input('Você faz aniversário que mês do ano? ')
ano = int(input('Você nasceu em qual ano? '))

mes_lower = mes.lower()
mes_id = 0

if mes_lower == 'janeiro':
    mes_id = 1
    
elif mes_lower == 'fevereiro':
    mes_id = 2
    
elif mes_lower == 'março':
    mes_id = 3

elif mes_lower == 'abril':
    mes_id = 4
    
elif mes_lower == 'maio':
    mes_id = 5
    
elif mes_lower == 'junho':
    mes_id = 6

elif mes_lower == 'julho':
    mes_id = 7

elif mes_lower == 'agosto':
    mes_id = 8

elif mes_lower == 'setembro':
    mes_id = 9

elif mes_lower == 'outubro':
    mes_id = 10

elif mes_lower == 'novembro':
    mes_id = 11

elif mes_lower == 'dezembro':
    mes_id = 12
    

if (mes_id < mes_atual) or (mes_id == mes_atual and dia <= dia_atual):
    idade = ano_atual - ano

elif (mes_id > mes_atual) or (mes_id == mes_atual and dia > dia_atual):
    idade = ano_atual - ano - 1   
    
    

print(f'Você faz aniversário no dia {dia} de {mes} de {ano} e você tem {idade} anos de idade. Correto? ')

resposta = input(" ")

signo= ""

if (mes_id == 3 and dia >= 21) or (mes_id == 4 and dia <= 19):
    signo = "Áries"
elif (mes_id == 4 and dia >= 20) or (mes_id == 5 and dia <= 20):
    signo = "Touro"
elif (mes_id == 5 and dia >= 21) or (mes_id == 6 and dia <= 20):
    signo = "Gêmeos"
elif (mes_id == 6 and dia >= 21) or (mes_id == 7 and dia <= 22):
    signo = "Câncer"
elif (mes_id == 7 and dia >= 23) or (mes_id == 8 and dia <= 22):
    signo = "Leão"
elif (mes_id == 8 and dia >= 23) or (mes_id == 9 and dia <= 22):
    signo = "Virgem"
elif (mes_id == 9 and dia >= 23) or (mes_id == 10 and dia <= 22):
    signo = "Libra"
elif (mes_id == 10 and dia >= 23) or (mes_id == 11 and dia <= 21):
    signo = "Escorpião"
elif (mes_id == 11 and dia >= 22) or (mes_id == 12 and dia <= 21):
    signo = "Sagitário"
elif (mes_id == 12 and dia >= 22) or (mes_id == 1 and dia <= 19):
    signo = "Capricórnio"
elif (mes_id == 1 and dia >= 20) or (mes_id == 2 and dia <= 18):
    signo = "Aquário"
elif (mes_id == 2 and dia >= 19) or (mes_id == 3 and dia <= 20):
    signo = "Peixes"
    
print(f"Então você é do signo de {signo}")

