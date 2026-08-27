import requests

def buscar_preco_jogo(nome_jogo):
    # Base URL da API do CheapShark para buscar jogos pelo título
    url = f"https://www.cheapshark.com/api/1.0/games?title={nome_jogo}"
    
    print(f"Buscando informações para: {nome_jogo}...")

    cabecalhos = {
        "User-Agent": "GameHypeStreamer/1.0 (seu_email@email.com)"
    }
    
    # 1. Fazemos a requisição GET
    resposta = requests.get(url, headers=cabecalhos)
    
    # 2. Convertemos a resposta para JSON (que o Python lê como Lista/Dicionário)
    dados = resposta.json()
    
    # 3. Verificamos se a API encontrou algum jogo (se a lista não está vazia)
    if dados:
        # SUA MISSÃO: Preencher as interrogações para pegar o primeiro jogo da lista
        # e depois pegar os valores do nome e do preço!
        
        primeiro_jogo = dados[0]
        nome_real = primeiro_jogo['external']
        preco = primeiro_jogo['cheapest']
        
        print(f"Jogo encontrado: {nome_real}")
        print(f"Menor preço atual: US$ {preco}")
    else:
        print("Nenhum jogo encontrado.")

# Chamamos a função aqui embaixo para testar:
buscar_preco_jogo("batman")