# pipeline-dados-bh
Pipeline de dados sobre o custo de vida em BH: dólar, combustível e inflação, do dado bruto ao painel
# pipeline-dados-bh

Quanto custa viver em BH? Este projeto junta dados públicos de dólar, combustível e inflação, do dado bruto ao painel.

Estou construindo ele enquanto leio "Fundamentos de Engenharia de Dados", de Joe Reis e Matt Housley.

## Etapas

- [x] Ingestão da cotação do dólar (API do Banco Central)
- [ ] Preços de combustível (ANP) e banco de dados
- [ ] Inflação (IBGE) e modelagem com SQL
- [ ] Automação e testes de qualidade
- [ ] Painel no Power BI

## O que já funciona

O script `buscar_dolar.py` busca as cotações do dólar dos últimos 30 dias e salva a resposta sem alterações em `data/raw`. Cada arquivo leva a data da execução no nome, para guardar o histórico.

## Como rodar (Windows)

```
git clone https://github.com/ThianCris/pipeline-dados-bh.git
cd pipeline-dados-bh
python -m venv .venv
.venv\Scripts\activate
pip install requests
python buscar_dolar.py
```