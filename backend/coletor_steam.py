import requests

def simular_analise_sentimento(texto):
    """
    Uma IA simples baseada em regras (Léxico Básico) para calcular a positividade.
    """
    texto_minusculo = texto.lower()
    
    palavras_positivas = ["bom", "ótimo", "maravilhoso", "melhor", "incrível", "perfeito", "obra-prima", "recomendo"]
    palavras_negativas = ["ruim", "horrível", "péssimo", "pior", "lixo", "bug", "crash", "não recomendo", "decepcionante"]
    
    pontos = 0
    for palavra in palavras_positivas:
        if palavra in texto_minusculo:
            pontos += 0.5
            
    for palavra in palavras_negativas:
        if palavra in texto_minusculo:
            pontos -= 0.5
            
    # Mantém a pontuação entre -1.0 (Ódio) e 1.0 (Amor)
    pontos = max(-1.0, min(1.0, pontos))
    return pontos

def buscar_reviews_steam(app_id):
    url = f"https://store.steampowered.com/appreviews/{app_id}?json=1&language=brazilian"
    resposta = requests.get(url)
    dados = resposta.json()
    
    lista_de_avaliacoes = dados['reviews']
    print(f"Encontramos {len(lista_de_avaliacoes)} avaliações. Iniciando a Análise Lexical Simulada...\n")
    
    # Nossa variável global de Hype
    soma_notas = 0
    
    for avaliacao in lista_de_avaliacoes:
        texto_do_jogador = avaliacao['review']
        
        # AQUI MUDAMOS! Usamos a nossa função em vez do LeIA
        nota = simular_analise_sentimento(texto_do_jogador)
        soma_notas += nota
        
        print(f"COMENTÁRIO: {texto_do_jogador[:100]}...") # Corta em 100 caracteres para ficar limpo
        print(f"RESULTADO: {nota}\n")
        print("-" * 50)
        
    media_hype = soma_notas / len(lista_de_avaliacoes)
    print(f"\n🎮 NOTA FINAL DE HYPE DO JOGO: {media_hype:.2f} (De -1.0 a 1.0)")

# Testando com o ID 1086940 (Baldur's Gate 3)
buscar_reviews_steam(1086940)