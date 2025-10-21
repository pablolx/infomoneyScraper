from infomoney_scraper import noticias_infomoney, criar_csv



if __name__ == '__main__':
    noticias = noticias_infomoney()
    criar_csv(noticias)



