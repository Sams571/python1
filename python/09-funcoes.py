#Função - void
def  saudacao():
    print ('Olá, tudo be?')

#acessando a função
saudacao

#Função com parâmetro
def saudacao(nome):
    print('Olá,',nome)

#Acessando a Função
saudacao('Ana')

#função de retorno
def soma(a, b):
    return a + b

resultado = soma(5, 3)
print(resultado)

#Exemplo com tratamento de erro
try:
    numero = int(input('Digite um número:'))
    print(numero)
except:
    print('Voce digiyou algo inválido')

#Try  e Expect usando Else e Finally juntos
try:
    numero = float(input('Digite um número: '))
except ValueError:
    print('Erro: entrada inválida')
else:
    print('Você digitou',numero)
finally:
    print('Progama finalizado')



#loop com try e expect
while True:
    try:
        n = int(input('Digite um numero: '))    
        print(n)
        break
    except ValueError:
        if input('Tentar novament? (s/n):').lower() != 's':
            break

#exemplo de função com try e except
def dividir(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        return 'Erro: divisão por zero'

print(dividir(10,2))


#entrada do usuario
a = float(input('Digite o primeiro número:'))
b = float(input('Digite o segundo número:'))
print(dividir(a,b))

#entrada do  usuário
while True:
    try:
        n = int(input('Digite um numero: '))    
        print(n)
        break
    except ValueError:
        if input('Tentar novament? (s/n):').lower() != 's':
            break



