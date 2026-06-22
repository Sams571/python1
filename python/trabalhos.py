#1. Exercício – Bicicletário (condicional + operadores) 
#• Até 2 horas → R$ 5,00 
#• Mais de 2 até 5 horas → R$ 10,00 
#• Acima de 5 horas → R$ 15,00 
#Tarefa: Crie um programa que: 
#1. Peça ao usuário o número de horas. 
#2. Use if, elif e else para determinar o valor a pagar. 
#3. Mostre o valor final. 
#Desafio extra: 
#Verifique se o valor digitado é maior que 0 usando operadores de comparação. 

n = int(input('Quantas horas você ficou?'))
print(n)

if n <= 2: 
 print('Você tem que pagar apenas 5 reais!')
elif n <= 5:
 print('Você tem que pagar 10 reais!')
else:
 print('Você tem que pagr 15 reais!')







