import requests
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
    return noticias

