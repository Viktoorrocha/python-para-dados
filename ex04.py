# Exercício 04 - Condicional if
# Filtra apenas as compras com valor informado. Nos dados reais do
# PNCP, muitos registros vêm com valor estimado zerado, então esse
# filtro é um passo básico de qualidade antes de qualquer análise.

compras = [
    {"municipio": "Manaus", "orgao": "SUSAM", "valor": 225125.18},
    {"municipio": "Parintins", "orgao": "PREFEITURA", "valor": 180000.00},
    {"municipio": "Itacoatiara", "orgao": "PREFEITURA", "valor": 95000.50},
    {"municipio": "Coari", "orgao": "SECRETARIA DE SAUDE", "valor": 0.00},
]

for compra in compras:
    # Só entra quem tem valor maior que zero
    if compra["valor"] > 0:
        print(f"Municipio : {compra['municipio']} | R$ : {compra['valor']:,.2f}")
