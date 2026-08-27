import requests

# 1. Nossa função agora recebe um parâmetro dinâmico
def buscar_preco_jogo(nome_jogo):
    
    # SUA MISSÃO (Momento Socrático 1): 
    # Como injetamos a variável nome_jogo no meio dessa URL? 
    # (Dica: Lembre-se do 'f' antes das aspas que usamos no coletor da Steam!)
    url = f"https://www.cheapshark.com/api/1.0/games?title={nome_jogo}&limit=1"
    
    cabecalhos = {'User-Agent': 'GameHypeStreamer/1.0'}
    resposta = requests.get(url, headers=cabecalhos)
    dados = resposta.json()
    
    # Se a API encontrou algum jogo...
    if len(dados) > 0:
        primeiro_jogo = dados[0]
        nome_real = primeiro_jogo['external']
        preco = primeiro_jogo['cheapest']
        
        # SUA MISSÃO (Momento Socrático 2):
        # Como devolvemos esses dados em formato de Dicionário em vez de usar print?
        # (Dica: É a palavra em inglês para "retornar", a mesma que usamos na nossa IA caseira)
        return {"nome": nome_real, "preco": preco}
    else:
        # Se o jogo não existir (ex: o usuário digitou errado)
        return None