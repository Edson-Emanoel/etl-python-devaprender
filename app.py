from selenium import webdriver
from selenium.webdriver.common.by import By # Permite localizar elementos na página
import os 
from time import sleep

# Passo 1 
driver = webdriver.Chrome()
driver.get('https://devaprender-play.netlify.app/')
sleep(5)

# Passo 4
# Passo 2   
produtos = driver.find_elements(
    By.XPATH,
    "//h3[@class='text-lg font-semibold text-gray-900 group-hover:text-indigo-600']"
)

# Passo 3
precos = driver.find_elements(
    By.XPATH,
    "//p[@class='text-2xl font-bold text-indigo-600']"
)

# Passo 5
for produto, preco in zip(produtos, precos):
    with open('produtos.csv', 'a', encoding='utf-8') as arquivo:
        arquivo.write(f'{produto.text},{preco.text}{os.linesep}')

input('') 