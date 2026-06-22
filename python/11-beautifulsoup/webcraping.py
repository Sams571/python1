# OBS de aula: Todo front-end é construído em HTML e CSS
 
#Requisição de biblioteca
import requests
 
#Importando a biblioteca BeautifulSoup, que faz a raspagem de inforamções de um site e traz em texto ou html
from bs4 import BeautifulSoup
 
pagina = requests.get('https://quotes.toscrape.com/')
dados_pagina = BeautifulSoup(pagina.text, 'html.parser')
todas_frasesrapidas = dados_pagina.find_all('span', itemprop="text")
for div in todas_frasesrapidas:
    print(div.text)
 
#(print(dados_pagina.prettify()))
 
'''
todas_frases = dados_pagina.find_all('div', class_="quote")
 
for div in todas_frases:
    #print(div)
    texto = div.find('span', class_='text').text
    print (texto)
'''
 
 

















