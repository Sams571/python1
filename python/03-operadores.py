#Operadores de Comparação 
a = 10
b = 5

print(a > b)  #maior que
print(a < b)  #menor que
print(a == b) # igual
print(a != b) #diferentes
print(a >= b) #maior ou igual
print(a <= b) # menor ou igual

#Operadores Lógicos 
numero = 10

print('Operadores Lógicos')
#No AND o resultado é True se os dois lados forem true
print(numero > 5 and numero <15)

#no OR o resultado é True se somente um dos lados for True
print(numero < 5 or numero ==10)

#NOT pega bool original e nega ele
print(not (numero > 5))