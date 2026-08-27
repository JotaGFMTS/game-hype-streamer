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

def buscar_hype_steam(app_id):
    url = f"https://store.steampowered.com/appreviews/{app_id}?json=1&language=brazilian"
    resposta = requests.get(url)
    dados = resposta.json()
    
    lista_de_avaliacoes = dados['reviews']
    
    # Proteção contra Divisão por Zero! 
    if len(lista_de_avaliacoes) == 0:
        # SUA MISSÃO 1: Se não tem avaliações, o hype é neutro. Que número (de -1 a 1) representa neutralidade?
        return {"hype": 0.0, "avaliacoes_analisadas": 0}
        
    soma_notas = 0
    for avaliacao in lista_de_avaliacoes:
        texto_do_jogador = avaliacao['review']
        nota = simular_analise_sentimento(texto_do_jogador)
        soma_notas += nota
        
    media_hype = soma_notas / len(lista_de_avaliacoes)
    
    # SUA MISSÃO 2: Como devolvemos esse dicionário final para quem chamou a função?
    # (A mesma palavra que usamos no preco.py)
    return {"hype": round(media_hype, 2), "avaliacoes_analisadas": len(lista_de_avaliacoes)}