from flask import Flask, jsonify # type: ignore
from preco import buscar_preco_jogo
from coletor_steam import buscar_hype_steam

app = Flask(__name__)

@app.route('/')
def rota_principal():
    return "Olá, mundo! O servidor do Game Hype Streamer está online! 🚀"

@app.route('/api/preco/<nome_do_jogo>')
def rota_preco(nome_do_jogo):
    resultado = buscar_preco_jogo(nome_do_jogo)
    if resultado:
        return jsonify(resultado)
    else:
        return jsonify({"erro": "Jogo não encontrado"}), 404

# NOVA ROTA: O <app_id> captura o número do jogo na barra de endereços
@app.route('/api/hype/<app_id>')
def rota_hype(app_id):
    
    # SUA MISSÃO 2: Como chamamos a função que importamos lá em cima 
    # e passamos a variável 'app_id' para dentro dela?
    resultado = buscar_hype_steam(app_id)
    
    if resultado:
        return jsonify(resultado)
    else:
        return jsonify({"erro": "Não foi possível analisar o hype"}), 404

if __name__ == '__main__':
    app.run(debug=True, port=8080)