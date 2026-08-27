from flask import Flask, jsonify  # type: ignore
from flask_cors import CORS   # type: ignore
from preco import buscar_preco_jogo
from coletor_steam import buscar_hype_steam

app = Flask(__name__)
CORS(app)  # 2. Ativamos o CORS para liberar o acesso ao nosso Frontend!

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

@app.route('/api/hype/<app_id>')
def rota_hype(app_id):
    resultado = buscar_hype_steam(app_id)
    if resultado:
        return jsonify(resultado)
    else:
        return jsonify({"erro": "Não foi possível analisar o hype"}), 404

if __name__ == '__main__':
    app.run(debug=True, port=8080)