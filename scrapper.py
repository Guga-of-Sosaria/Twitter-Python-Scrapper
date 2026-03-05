from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
from bs4 import BeautifulSoup
import pandas
import time
import os

username = "OoCPokemon"
Numero_de_postagens = 4

driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))
driver.get(f"https://twitter.com/{username}")
time.sleep(5)
pagina = driver.page_source
driver.quit()


soup = BeautifulSoup(pagina, "html.parser")
postagens = soup.find_all('article', {'data-testid': 'tweet'})
dados = []
i = 0
for postagem in postagens:
    nome_elemen = postagem.find("div", {"data-testid":"User-Name"})
    nome = nome_elemen.text if nome_elemen else "N/A"

    texto_elemen = postagem.find("div", {"data-testid":"tweetText"})
    texto = texto_elemen.text if texto_elemen else "N/A"

    time_elemen = postagem.find('time')
    data = time_elemen.text if time_elemen else "N/A"

    media = "Sim" if postagem.find('img', alt=lambda x: x and 'image' in x.lower()) or postagem.find('video') else "Não"

    dados.append({"Autor":nome, 
                  "Texto":texto, 
                  "Data":data, 
                  "Tem mídia?":media})

    i += 1
    if i == Numero_de_postagens:
        break

dataFrame = pandas.DataFrame(dados)

dataFrame.to_csv("postagens.csv")
print(dataFrame)
