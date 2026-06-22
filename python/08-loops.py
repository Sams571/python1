#loop for
for i in range(1, 6):
 print(i)

frutas = ['maçã', 'banana', 'uva']
for frutas in frutas:
 print(frutas)

#loop for continue (pula o 5)
for j in range(1, 11):
    if j ==5:
        continue
    print(j)

#loop for com break (para no 4)
for m in range(1, 11):
    if j == 5:
        break
    print(m)

#usando o continue e break juntos
for n in range(1, 11):
    if n == 8:
        break #para o loop quando chegar no 


#loop while
contador = 1

while contador <= 5:
    print(contador)
    contador += 1 #incremento


    texto = ""
 
while texto != "sair":
    texto = input("Digite algo (ou 'sair' para parar:): ")






