#Exercício 1 – Cálculo com resto e arredondamento 
#Pergunta: 
#Peça dois números ao usuário e mostre: 
#• O resto da divisão entre eles 
#• O primeiro número arredondado para cima 
#• O segundo número arredondado para baixo 

import math

a = float(input('Digite o primeiro número:'))
b = float(input('Digite o segundo número:'))
print (math.fmod(a,b))
print(math.ceil(a))
print(math.floor(b))


print ('proximo exrcicio')

#exercício 2 – Cadastro simples com dicionário 
#Pergunta: 
#Passo a passo: 
#1. Criar um dicionário vazio. 
#2. Solicitar ao usuário nome completo, salário e profissão. 
#3. Adicionar essas informações ao dicionário. 
#4. Exibir todas as chaves e valores. 
#5. Verificar se a chave "salário" existe. 
#6. Exibir apenas os valores usando .values().

d = {
}


n = input ('Qual é o seu nome?')
s = float(input('Qual é o seu salário?'))
p = input ('Qual é a sua profissão?')

d['nomecompleto'] = n
d['salário'] = s
d['profissão'] = p
print(d)

print ('proximo exrcicio')

#Exercício 3 – Loop com contagem regressiva 
#Pergunta: 
#Mostre uma contagem regressiva de 10 até 1, mas: 
#• Não exiba o número 7 
#• Pare se chegar ao número 3 


for i in range(10, 0, -1):
    if i == 7:
        continue  # não exibe o 7

    if i == 3:
        break  # para ao chegar no 3

    print(i)

#Exercício 4 Função
def saudacao():
    nome = input("Olá, qual seu nome? ")
    print("Prazer,", nome)
 
def escolher_carros():
    carros = ["Ferrari", "Lamborghini", "Bugatti", "Porsche"]
    precos = [1000000, 2000000, 3000000, 1500000]
 
    print("\nEscolha entre os 4 carros:")
    print("0 - Ferrari")
    print("1 - Lamborghini")
    print("2 - Bugatti")
    print("3 - Porsche")
 
    total = 0
 
    quantidade = int(input("\nQuantos carros você quer escolher? "))
 
    for i in range(quantidade):
        opcao = int(input(f"\nEscolha o carro {i+1} (0 a 3): "))
 
        if 0 <= opcao <= 3:
            print("Você escolheu:", carros[opcao])
            print("Valor: R$", precos[opcao])
            total += precos[opcao]
        else:
            print("Opção inválida!")
 
    print("\nTotal da compra: R$", total)
   
  
# execução
saudacao()
escolher_carros()
print ('proximo exrcicio')

#5 Exercício pessoa
input("Digite seu nome: ")
 
# senha correta
senha_correta  = "111maça"
 
# variável inicial
senha = ""
 
# loop while
while senha != senha_correta:
 
    senha = input("Digite a senha: ")
 
    if senha != senha_correta:
 
        print("Senha incorreta! Tente novamente.")
 
# quando acertar
print("Ok, Acesso liberado ")
 
 #Exercício 6
import math
 
# 1. função
def calcular_raiz(valor):
    try:
        # 2. converter para número
        numero = float(valor)
 
        # 3. verificar negativo
        if numero < 0:
            return "Erro: número negativo não tem raiz real!"
 
        # 4. calcular raiz
        return math.sqrt(numero)
 
    # 5. tratar erro (texto errado)
    except ValueError:
        return "Erro: digite apenas números!"
 
# 6. pedir valor ao usuário
valor = input("Digite um número: ")
 
# 7. mostrar resultado
resultado = calcular_raiz(valor)
print("Resultado:", resultado)
 