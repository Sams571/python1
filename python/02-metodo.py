#soma
num1 = input ('informe o primeiro numero: ')
num2 = input ('Informe o segundo numero: ')
 
soma = int(num1) + int(num2)
 
print (soma)

soma = int(num1) + int(num2)
subtracao = int(num1) - int(num2)
divisao = int(num1) / int(num2)
moduloresto = int(num1) % int(num2)
mutiplicacao = int(num1) * int(num2)
potenciacao = int(num1) ** int(num2)

print(soma)
print(subtracao)
print(divisao)
print(moduloresto)
print(moduloresto)
print(mutiplicacao)
print(potenciacao)

# o comando type retorna o tipo da variável
print(type(num1))
print(type(soma))

#calcular área
lado1 = input ('informe o primeiro lado:')
lado2 = input ('informe o segundo lado:')
 
# o metodo isnumeric valida se uma variável é um numero inteiro
print ('Lado1 é numerico?' , lado1.isnumeric())
print ('Lado2 é numerico?' , lado2.isnumeric())

area = float(lado1)  * float(lado2)
print('A area do quadrado é:  {}'   . format(area) )


nomecompleto = input('informe o seu nome completo: ')
# função len retorno a quamtidade de caracteres de uma variável
print('1. Quantitade de carcteres: ',  len(nomecompleto))



#metodos utilizados:
#upper = transforma um texto em maiuculo
#lower = transforma um trxto em minusculo
#capitalize = somente a primeira letra em maiusculo
print('2. Nome em maiusculo:', nomecompleto.upper())
print('3. Nome em minusculo:' , nomecompleto.lower())
print('4.Primeira letra em maiusculo:',nomecompleto.capitalize())







