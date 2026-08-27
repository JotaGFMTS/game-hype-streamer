// Selecionamos os elementos da nossa tela HTML através dos IDs que criamos
const inputJogo = document.getElementById('nome-jogo');
const btnBuscar = document.getElementById('btn-buscar');
const boxPreco = document.getElementById('box-preco');
const boxHype = document.getElementById('box-hype');

// Ouvimos o evento de clique do usuário no botão
btnBuscar.addEventListener('click', async () => {
    const nomeDoJogo = inputJogo.value.trim();
    
    if (!nomeDoJogo) {
        alert('Por favor, digite o nome de um jogo!');
        return;
    }

    // Mostramos uma mensagem de carregando enquanto a API responde
    boxPreco.innerHTML = '<p>Buscando preços...</p>';
    boxHype.innerHTML = '<p>Analisando o Hype da comunidade...</p>';

    try {
        // 1. Buscando o Preço na nossa API Flask
        const respostaPreco = await fetch(`http://127.0.0.1:8080/api/preco/${nomeDoJogo}`);
        const dadosPreco = await respostaPreco.json();

        if (respostaPreco.ok) {
            boxPreco.innerHTML = `
                <h3>🛒 Melhor Preço Encontrado</h3>
                <p><strong>Jogo:</strong> ${dadosPreco.nome}</p>
                <p><strong>Preço:</strong> $ ${dadosPreco.preco}</p>
            `;
            
            // Dica de Sênior: Como Baldur's Gate 3 usa ID fixo na Steam (1086940), 
            // vamos aproveitar que achamos o jogo e buscar o Hype dele logo em seguida!
            buscarHype(1086940); // (No futuro podemos automatizar o ID da Steam por busca)
        } else {
            boxPreco.innerHTML = `<p style="color: #ff5555;">${dadosPreco.erro}</p>`;
            boxHype.innerHTML = '';
        }

    } catch (error) {
        console.error('Erro ao buscar dados:', error);
        alert('Erro ao conectar com o servidor Python. O Flask está ligado?');
    }
});

// Função auxiliar para buscar o Hype da Steam
async function buscarHype(appId) {
    try {
        const respostaHype = await fetch(`http://127.0.0.1:8080/api/hype/${appId}`);
        const dadosHype = await respostaHype.json();

        if (respostaHype.ok) {
            boxHype.innerHTML = `
                <h3>🔥 Análise de Hype (Steam BR)</h3>
                <p><strong>Nota de Hype:</strong> ${dadosHype.hype} (de -1 a 1)</p>
                <p><strong>Reviews Analisadas:</strong> ${dadosHype.avaliacoes_analisadas}</p>
            `;
        }
    } catch (error) {
        console.error('Erro ao buscar hype:', error);
    }
}