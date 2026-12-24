# Exercício 05 - Soma com acumulador
# Soma os valores das compras com valor informado, ignorando os
# registros zerados. Lista maior, com valores na casa dos milhões,
# como nos pregões reais do Amazonas.

compras = [
    {"municipio": "Manaus", "orgao": "SUSAM", "valor": 12500000.00},
    {"municipio": "Parintins", "orgao": "PREFEITURA", "valor": 3840000.75},
    {"municipio": "Itacoatiara", "orgao": "PREFEITURA", "valor": 2150000.50},
    {"municipio": "Coari", "orgao": "SECRETARIA DE SAUDE", "valor": 0.00},
    {"municipio": "Manacapuru", "orgao": "PREFEITURA", "valor": 5720000.00},
    {"municipio": "Tabatinga", "orgao": "SECRETARIA DE EDUCACAO", "valor": 1980000.25},
    {"municipio": "Sao Gabriel da Cachoeira", "orgao": "COMANDO DO EXERCITO", "valor": 7286967.28},
    {"municipio": "Barreirinha", "orgao": "PREFEITURA", "valor": 6694649.64},
    {"municipio": "Pauini", "orgao": "PREFEITURA", "valor": 444655.21},
    {"municipio": "Nova Olinda do Norte", "orgao": "PREFEITURA", "valor": 0.00},
]

total = 0
for compra in compras:
    if compra["valor"] > 0:
        total = total + compra["valor"]
print(f" Total R$ : {total:,.2f}")