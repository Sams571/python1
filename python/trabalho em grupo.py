#1- Direito
#Um sistema jurídico deve receber a quantidade de processos ganhos e perdidos 
#por um advogado. Declare as duas variáveis acima e calcule a diferença entre 
#elas, após informe se o desempenho foi positivo ou negativo, caso acima de 10 
#ganhos é positivo.

# Processos 
# ganhos 15
# perdas 25
# total 40
print('1. DIREITO')
ganhos = float(input('Quantidade de processos ganhos: '))
perdidos = float(input('Quantidade de processos perdidos: '))
advogado = (ganhos + perdidos) / 2
if ganhos > 10: 
    print('ganhos')
elif perdidos >= 25:
 print('Você ganhou meus parabéns')  


print('proximo exercicio')

#2- Games 
#Em um jogo de RPG, o usuário informa seu nível e a quantidade de experiência 
#atual. Faça um algoritmo que calcule quanto falta para atingir o próximo nível 
#(considerando que precisa de 100 pontos) e informe se já avançou ou não. 


nivel = int(input('Qual é o seu nível?'))
xp = int(input('Quanto de xp voce tem ?'))
print(nivel,xp)

xp_faltante = 100 - xp

if xp_faltante > 0:
    print(xp_faltante)
elif xp == 100:
    # upou


 if nivel >= 100:
    print(' Você ta no nivel máximo')
elif nivel >= 60:
    print('parece que não falta muito para ce tornar um verdadeiro guerreiro falta apenas 40 niveis')
else: xp_faltante = 100 - xp

print('Você tá muito fraco vai upar')

print('proximo exercicio')

# 3-Veículos
#Crie um programa de lógica que receba a quantidade de litros abastecidos e o 
#preço por litro de combustível. Calcule o valor total e informe se o gasto 
#ultrapassou R$200.
#print('3. VEICULOS'

gasolina = int(input('Quanto de gasolina você quer colocar?'))
print(gasolina)

if gasolina >=200:
 print('Seu tanque ta cheio vai ultrapassar 200')
elif gasolina >= 150:
 print('Você tá na metade do tanque')
else: gasolina >= 40
print ('Seu tanque tá vazio vai encher')

print('proximo exercicio')


# 4-Joias 
#Uma loja deseja calcular o preço final de uma joia aplicando um aumento 
#percentual informado pelo usuário. Crie uma variável que calcule esse reajuste e 
#mostre o novo valor. 
# percentual de 25% "aumento"
# Solicita o valor da joia
print('4. JOIAS')
valores = ('Valores Joias R$:', 850, 980, 380, 1200, 710)
print(valores)
valor = float(input('Digite o valor da joia: R$ '))
percentual = float(input('Digite o percentual de aumento: '))
novo_valor = valor + (valor * percentual / 100)
print('O novo valor da joia é: R$', novo_valor) 

print('proximo exercicio')


#5-Educação 
#Desenvolva um programa que receba duas notas de um aluno, calcule a média e 
#informe também se a média é maior, menor ou igual a 6. 
# Solicita as notas
print('5. NOTAS')
nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda nota: '))
media = (nota1 + nota2) / 2
print("Média:", media)
if media > 6:
    print('A média é maior que 6.')
elif media < 6:
    print('A média é menor que 6.')
else:
    print('A média é igual a 6.')

print('proximo exercicio')

#6- Pesquisa Clínica 
#Um pesquisador coleta a idade de um participante. Crie um algoritmo que 
#verifique se a idade é maior de 18 e(AND) menor de 60, determinando se ele pode 
#participar do estudo.

print('6. PESQUISA CLINICA')
idade = int(input('Digite a idade do participante: '))
if idade > 18 and idade < 60:
    print('Pode participar do estudo.')
else:
    print('Não pode participar do estudo.')



