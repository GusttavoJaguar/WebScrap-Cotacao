import requests
from bs4 import BeautifulSoup
import pandas as pd

def obter_cotacoes_moedas(url):
    # Fazendo a solicitação HTTP para a URL
    response = requests.get(url)

    # Verificando se a solicitação foi bem-sucedida (status code 200)
    if response.status_code == 200:
        # Analisando o conteúdo HTML da página usando BeautifulSoup
        soup = BeautifulSoup(response.content, 'html.parser')

        # Encontrando a tabela que contém as cotações de moedas
        tabela_moedas = soup.find('table', class_='genTbl closedTbl crossRatesTbl')

        # Verificando se a tabela foi encontrada
        if tabela_moedas:
            # Extraindo os dados da tabela
            dados_moedas = []
            linhas = tabela_moedas.find_all('tr')
            for linha in linhas:
                colunas = linha.find_all('td')
                if len(colunas) >= 4:  # Verificando se há dados suficientes
                    cod = colunas[1].text.strip()
                    comp = colunas[2].text.strip()
                    venda = colunas[3].text.strip()
                    max = colunas[4].text.strip()
                    min = colunas[5].text.strip()
                    vari = colunas[6].text.strip()
                    var = colunas[7].text.strip()
                    hora = colunas[8].text.strip()
                    dados_moedas.append((cod, comp, venda, max, min, vari, var, hora))

            return dados_moedas
        else:
            print("Tabela de moedas não encontrada")
            return None
    else:
        print("Falha ao obter a página")
        return None

# URL da página que contém as cotações de moedas
url = "https://br.investing.com/currencies/"

# Chamando a função para obter as cotações de moedas
cotacoes_moedas = obter_cotacoes_moedas(url)


# Verificando se as cotações de moedas foram obtidas com sucesso
if cotacoes_moedas:
    
    # Criando um DataFrame Pandas com as cotações de moedas
    df_cotacoes_moedas = pd.DataFrame(cotacoes_moedas, columns=['Código', 'Compra', 'Venda', 'Máxima', 'Mínima', 'Variação', 'Var. %', 'Hora'])
    # Salvando o DataFrame em um arquivo CSV
    df_cotacoes_moedas.to_csv('cotacoes.csv', index=False)
    # Imprimindo o DataFrame
    print(df_cotacoes_moedas)
else:
    print("Não foi possível obter as cotações de moedas")