import requests
import csv

# -----------------------------------------------
# DESAFIO P2
# NOME: Davi Santos Garcia Muniz 
# MATRICULA: 202514853
#
# Observação:
# - Sou iniciante, mas tentei organizar o código de forma clara
#   e com pequenas lógicas de verificação.
# -----------------------------------------------


API_URL = "https://apicadprev.trabalho.gov.br/DAIR_CARTEIRA"


params = {
    "nr_cnpj_entidade": "29.131.075/0001-93",
    "sg_uf": "RJ",
    "dt_ano": 2025
}

try:
    print(" Realizando requisição para a API...")
    response = requests.get(API_URL, params=params)

    # Verificando da requisição 
    if response.status_code != 200:
        print(" Erro ao acessar a API. Código:", response.status_code)
        exit()

    dados = response.json()

    # Caso a API retorne algo inesperado
    if not isinstance(dados, list):
        print(" A API retornou um formato inesperado.")
        exit()

    
    dados_2025 = []

    for item in dados:
        
        if str(item.get("dt_ano")) == "2025":
            mes = item.get("dt_mes")
            montante = item.get("vl_investimento")

            
            if mes is not None and montante is not None:
                dados_2025.append([mes, montante])

    # Ordenando por mês 
    dados_2025.sort(key=lambda x: x[0])

    # Criando arquivo CSV de saída
    nome_arquivo = "investimentos_marica_2025.csv"

    with open(nome_arquivo, "w", newline="", encoding="utf-8") as csvfile:
        escritor = csv.writer(csvfile)
        escritor.writerow(["mes", "montante_investido"])
        escritor.writerows(dados_2025)

    print(" Arquivo CSV gerado com sucesso!")
    print(" Nome do arquivo:", nome_arquivo)

except Exception as erro:
    print(" Ocorreu um erro inesperado:")
    print(erro)
