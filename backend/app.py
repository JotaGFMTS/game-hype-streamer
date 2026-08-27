from flask import Flask

# 1. Inicializamos o nosso "Garçom" (Servidor Web)
app = Flask(__name__)

# 2. Criamos a nossa primeira Rota (o endereço principal do site)
@app.route('/')
def rota_principal():
    return "Olá, mundo! O servidor do Game Hype Streamer está online! 🚀"

# 3. Ligamos o servidor para ficar escutando os pedidos
if __name__ == '__main__':
    # O debug=True faz o servidor reiniciar sozinho sempre que salvarmos o arquivo!
    app.run(debug=True, port=8080)