from infomoney_scraper import noticias_infomoney
import pandas as pd




if __name__ == '__main__':
    noticias = noticias_infomoney()
    df = pd.DataFrame(noticias)
    df.to_excel('noticias_infomoney.xlsx', index=False)
    print("Dados salvos em noticias_infomoney.xlsx")

