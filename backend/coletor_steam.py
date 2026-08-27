import requests

def buscar_reviews_steam(app_id):
    url = f"https://store.steampowered.com/appreviews/{app_id}?json=1&language=all"
    resposta = requests.get(url)
    dados = resposta.json()
    
    # 1. Acessamos a gaveta que contém a lista de avaliações
    lista_de_avaliacoes = dados['reviews']
    
    print(f"Encontramos {len(lista_de_avaliacoes)} avaliações na primeira página. Analisando...\n")
    
    # 2. Fazemos um loop para passar por cada avaliação dentro da lista
    for avaliacao in lista_de_avaliacoes:
        
        # SUA MISSÃO: O texto que o usuário digitou fica guardado em uma chave
        # que tem exatamente o nome da palavra "avaliação" em inglês.
        texto_do_jogador = avaliacao['review']  
        
        print(f"COMENTÁRIO: {texto_do_jogador}\n")
        print("-" * 50) # Imprime uma linha pontilhada para separar visualmente

# Testando com o ID 1086940 (Baldur's Gate 3)
buscar_reviews_steam(1086940)