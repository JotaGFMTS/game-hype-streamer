# 🎮 Game Hype Streamer

Uma aplicação **Full-Stack** desenvolvida para analisar dados de mercado de jogos e o "Hype" da comunidade brasileira em tempo real. O sistema integra APIs externas de preços, web scraping/API de reviews da Steam e um motor de Inteligência Artificial baseado em Processamento de Linguagem Natural (NLP) para análise de sentimento.

---

## 🚀 Tecnologias Utilizadas

### Backend
* **Python 3.x**
* **Flask** (Micro-framework web para a API RESTful)
* **Flask-CORS** (Gerenciamento de políticas de segurança de origem cruzada)
* **Requests** (Requisições HTTP para consumo de APIs externas)
* **LeIA / Motor Lexical Customizado** (Análise de polaridade de sentimentos em PT-BR)

### Frontend
* **HTML5** (Estruturação semântica)
* **CSS3** (Estilização moderna e responsiva com tema Dark Mode)
* **JavaScript (ES6+)** (Consumo assíncrono de APIs com `Fetch` e `async/await`)

---

## 📌 Funcionalidades da Aplicação

1. **Busca Global de Preços:** Consulta o banco de dados da *CheapShark API* para encontrar o melhor preço e ofertas para o jogo pesquisado.
2. **Coleta de Reviews da Steam (PT-BR):** Conecta-se diretamente com a API da Steam filtrando avaliações exclusivamente em português brasileiro.
3. **Análise de Sentimento (Hype Index):** Aplica um algoritmo léxico para varrer os comentários dos jogadores, identificando elogios e críticas para calcular uma nota matemática de Hype variando de `-1.0` (Reputação Negativa) a `1.0` (Reputação Extremamente Positiva).
4. **Interface Dinâmica:** Painel web interativo que exibe os resultados em tempo real sem a necessidade de recarregar a página.

---

## 🛠️ Arquitetura do Projeto

```text
game-hype-streamer/
│
├── backend/
│   ├── app.py              # Servidor principal (Flask & Rotas da API)
│   ├── preco.py            # Módulo de integração com CheapShark API
│   └── coletor_steam.py    # Módulo de coleta de reviews e IA de Sentimentos
│
├── frontend/
│   ├── index.html          # Estrutura visual da aplicação
│   ├── style.css           # Estilização e design responsivo (Dark Gamer)
│   └── script.js           # Lógica de interação e consumo da API via Fetch
│
└── README.md               # Documentação oficial do projeto