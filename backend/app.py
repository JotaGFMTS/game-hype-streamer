from flask import Flask, jsonify # type: ignore

# SUA MISSÃO 1 (Momento Socrático):

from preco import buscar_preco_jogo

app = Flask(__name__)

@app.route('/')
def rota_principal():
    return "Olá, mundo! O servidor do Game Hype Streamer está online! 🚀"

# Nova rota dinâmica! O <nome_do_jogo> captura a palavra que o usuário digitar na barra de endereços
@app.route('/api/preco/<nome_do_jogo>')
def rota_preco(nome_do_jogo):
    
    # SUA MISSÃO 2 (Momento Socrático):
    # Como nós chamamos a função que acabamos de importar ali em cima, 
    # passando para dentro dela a variável 'nome_do_jogo'?
    resultado = buscar_preco_jogo(nome_do_jogo)
    
    if resultado:
        # O jsonify transforma nosso Dicionário Python em um JSON perfeito para navegadores
        return jsonify(resultado)
    else:
        return jsonify({"erro": "Jogo não encontrado"}), 404

if __name__ == '__main__':
    app.run(debug=True, port=8080)