'''JSON é a sigla para JavaScript Object Notation (Notação de Objeto JavaScript).
Trata-se de um formato leve de troca de dados, muito usado em programação e na internet.
 
Para que serve o JSON?
Ele é usado principalmente para:
Armazenar dados
Trocar informações entre sistemas (por exemplo, entre um site e um servidor)
Configurar aplicações
UTF-8 é o código do Brasil
 
Por que é importante?
Simples de ler e escrever (até para humanos)
Fácil de interpretar por máquinas
Independente de linguagem (funciona com Python, Java, JavaScript, etc.)'''
 
import json
with open('dados.json' , 'r', encoding = 'utf-8') as arquivo:
    dados = json.load(arquivo)
 
    print(dados)
    print(dados['nome'])
 
#convertendo json em str
texto = json.dumps(dados, indent=4, ensure_ascii=False)
print(texto)
 
#convertendo json em str
texto = json.dumps(dados,indent=4, ensure_ascii=False)
print (texto)

#convertendo str em json
pessoaNova = '{"primeironome": "Vania","idade":50 }'
dados = json.loads(pessoaNova)
print(dados)

#atualiazado
with open('dados.json' , 'r', encoding = 'utf-8') as arquivo:
    dados = json.load(arquivo)
 
dados['idade'] = 35 # alteração
 
with open('dados.json', 'w', encoding = 'utf-8') as arquivo:
    json.dump(dados,arquivo,indent=4,ensure_ascii=False)


