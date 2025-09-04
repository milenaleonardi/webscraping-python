import requests
import pandas as pd # pip install pandas
from bs4 import BeautifulSoup

resp = requests.get('https://jovempan.com.br/noticias/economia')

site = BeautifulSoup(resp.content, 'html.parser')

noticias = site.find_all('div', {'class': 'highlight-item'})
artigos = site.find_all('article') #tag article html

dados_noticias = []
dados_artigos = []

for noticia in noticias:
    print('-'*30)

    titulo = noticia.find('h2', {'class': 'post-title'})
    txtTitulo = titulo.find('a').text
    print(txtTitulo)

    link = titulo.find('a')
    link = link['href']
    dados_noticias.append([txtTitulo, link])
    print(link)

for artigo in artigos:
    print('-' * 30)

    titulo = artigo.find('h2', {'class': 'post-title'})
    txtTitulo = titulo.find('a').text
    print(txtTitulo)

    link = titulo.find('a')
    link = link['href']
    dados_artigos.append([txtTitulo, link])
    print(link)

#df = pd.DataFrame(dados, columns=['Título', 'Link'])
df = pd.DataFrame(dados_artigos, columns=['Título', 'Link'])
print(df)

from datetime import datetime
hj = datetime.now()
nome_arquivo = f'noticias-{hj.day}-{hj.month}-{hj.year}-{hj.hour}-{hj.minute}'

#df.to_csv('noticias_economia.csv', index=False, encoding='utf-8-sig')
df.to_csv(f'{nome_arquivo}', index=False, encoding='utf-8-sig')

#print("Arquivo CSV salvo com sucesso!")

##pegar noticias
##salvar em um arquivo (pandas)