import requests
import pandas as pd

from bs4 import BeautifulSoup


url = "https://www.infomoney.com.br/ultimas-noticias/"
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

def noticias_infomoney():
    noticias = []
    for item in soup.select('div[class="md:line-clamp-3"]'):
        titulo = item.select_one('h2').get_text(strip=True)
        link = item.select_one('a')['href']
        noticias.append({'Título': titulo, 'Link': link})

    print(f'iniciando script:')
    print(f'url: {url}\n'
          f'Total de notícias encontradas: {len(noticias)}')
    return noticias

def criar_csv(data_frame):
    nome_do_arquivo = input("Digite o nome do arquivo Excel (sem extensão): ") + '.xlsx'
    if data_frame is None or len(data_frame) == 0:
        print("Nenhuma notícia encontrada.")
    else:
        df = pd.DataFrame(data_frame)
        df.to_excel(nome_do_arquivo, index=False)
        print(f"Dados salvos em {nome_do_arquivo}")
