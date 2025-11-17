import requests #Bibliotecas para fazer requisições HTTP

cep = input("Digite o seu CEP (Somente números): ")
cep = cep.replace("-", "").replace(".", "")  #Vai tirar o - quando o usuario digitar

if len(cep) != 8 or not cep.isdigit():
    print("Cep Invalido digite até 8 numeros")
else:
    url = f"https://viacep.com.br/ws/{cep}/json/"
    resposta = requests.get(url)
    dados = resposta.json()
if "erro" in dados:
    print("CEP não encontrado")
else:
    logradouro  = dados.get("logradouro", "")
    complemento = dados.get("complemento", "")
    bairro      = dados.get("bairro", "")
    cidade      = dados.get("localidade", "")
    estado      = dados.get("estado", "")
    uf          = dados.get("uf", "")

    print(f"\n --- Endereço encontrado")
    print(f"Logradouro: {logradouro}")
    print(f"Complemento: {complemento}")
    print(f"Bairro: {bairro}")
    print(f"Cidade: {cidade}")
    print(f"Estado: {estado} - UF {uf}")