# Exercício 01 - Dicionário
# Cada compra pública pode ser representada como um dicionário:
# as chaves identificam os campos e os valores guardam os dados.
# É a mesma estrutura que a API do PNCP devolve em JSON.

compra = {
    "municipio": "Manaus",
    "orgao": "SUSAM",
    "valor": 225125.18
}

# Acesso pelo nome da chave
print(compra["orgao"])

# O valor fica guardado como número; a formatação é só na exibição
print(f"R$ {compra['valor']:,.2f}")
