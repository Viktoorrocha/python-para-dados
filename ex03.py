# Exercício 03 - Laço for
# Percorre a lista de compras uma a uma e imprime cada registro
# formatado, como uma prévia simples dos dados do PNCP.

compras = [
    {"municipio": "Manaus", "orgao": "SUSAM", "valor": 225125.18},
    {"municipio": "Parintins", "orgao": "PREFEITURA", "valor": 180000.00},
    {"municipio": "Itacoatiara", "orgao": "PREFEITURA", "valor": 95000.50},
    {"municipio": "Coari", "orgao": "SECRETARIA DE SAUDE", "valor": 0.00},
]

# A cada volta, "compra" guarda um dicionário da lista
for compra in compras:
    print(f"Municipio : {compra['municipio']} | Orgão : {compra['orgao']} | R$ : {compra['valor']:,.2f}")
