import json
import requests
from datetime import date, timedelta

hoje = date.today()
inicio = hoje - timedelta(days=30)
data_inicial = inicio.strftime("%m-%d-%Y")
data_final = hoje.strftime("%m-%d-%Y")

url = f"https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/CotacaoDolarPeriodo(dataInicial=@dataInicial,dataFinalCotacao=@dataFinalCotacao)?@dataInicial=%27{data_inicial}%27&@dataFinalCotacao=%27{data_final}%27&$format=json"
resposta = requests.get(url)
dados = resposta.json()



caminho = f"data/raw/dolar_{hoje}.json"

with open(caminho, "w", encoding="utf-8") as arquivo:
    json.dump(dados, arquivo, ensure_ascii=False, indent=2)

print("Arquivo salvo!")