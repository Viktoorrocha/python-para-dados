# Exercício 02 - Lista de dicionários
# Várias compras formam uma lista de dicionários, como o campo "data"
# que a API do PNCP devolve. Municípios variados do Amazonas,
# incluindo um valor zerado, comum nos dados reais.

compras = [
    {"municipio": "Manaus", "orgao": "SUSAM", "valor": 225125.18},
    {"municipio": "Parintins", "orgao": "PREFEITURA", "valor": 180000.00},
    {"municipio": "Itacoatiara", "orgao": "PREFEITURA", "valor": 95000.50},
    {"municipio": "Coari", "orgao": "SECRETARIA DE SAUDE", "valor": 0.00},
]

# Quantidade de compras na lista
print(len(compras))

# Índice começa em zero: compras[1] é a segunda compra
print(compras[1]["orgao"])
