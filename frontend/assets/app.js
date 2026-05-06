import { requireAuth, getCpf, clearCpf } from './auth.js';

export const API_BASE = 'http://localhost:8000/api';

export async function healthcheck() {
    const response = await fetch(API_BASE + '/health');
    return response.json();
}

requireAuth();

const cpf = getCpf();
const page = document.body.dataset.page;

const btnSair = document.getElementById('btn-sair');
if (btnSair) {
    btnSair.addEventListener('click', (event) => {
        event.preventDefault();
        clearCpf();
        window.location.href = 'login.html';
    });
}

// ===== Formatação (única transformação permitida no front — RF-004, RF-005, RF-012) =====
const brl = new Intl.NumberFormat('pt-BR', {
    style: 'currency',
    currency: 'BRL',
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
});

function formatBRL(valor) {
    return brl.format(valor);
}

function formatPercent(valor) {
    return `${valor.toFixed(2).replace('.', ',')}%`;
}

function readToken(name) {
    return getComputedStyle(document.documentElement).getPropertyValue(name).trim();
}

// ===== Bootstrap por página =====
if (page === 'home' && cpf) {
    bootstrapHome(cpf);
}

if (page === 'extrato' && cpf) {
    bootstrapExtrato(cpf);
}

async function bootstrapHome(cpfLogado) {
    const conteudo = document.getElementById('conteudo');
    conteudo.innerHTML = '<p class="muted">Carregando...</p>';

    let resposta;
    try {
        resposta = await fetch(`${API_BASE}/home/${cpfLogado}`);
    } catch {
        conteudo.innerHTML = '<p class="muted">Erro ao consultar. Verifique se o backend está em execução.</p>';
        return;
    }

    if (resposta.status === 404) {
        conteudo.innerHTML = '<p class="muted">CPF não encontrado.</p>';
        return;
    }

    if (!resposta.ok) {
        conteudo.innerHTML = '<p class="muted">Erro ao consultar a Home.</p>';
        return;
    }

    const home = await resposta.json();
    renderHome(conteudo, home);
}

function renderHome(conteudo, home) {
    const { resumo, carteira, evolucaoPatrimonial } = home;

    conteudo.innerHTML = `
        <div class="home-topo">
            <section class="card">
                <p>Seu patrimônio cresceu <strong>${formatBRL(resumo.crescimento30DiasValor)}</strong>
                   (<strong>${formatPercent(resumo.crescimento30DiasPercentual)}</strong>) nos últimos 30 dias.</p>
                <p>Você recebeu <strong>${formatBRL(resumo.proventos90Dias)}</strong>
                   em proventos nos últimos 90 dias.</p>
            </section>
            <section class="card card--total">
                <span class="muted">Patrimônio total</span>
                <span class="card__valor">${formatBRL(resumo.patrimonioTotal)}</span>
            </section>
        </div>

        <section class="card">
            <h2>Minha Carteira</h2>
            <div class="home-carteira">
                <div class="home-carteira__grafico">
                    <canvas id="carteira-donut"></canvas>
                </div>
                <table class="table">
                    <thead>
                        <tr>
                            <th>Classe</th>
                            <th class="text-right">Valor</th>
                            <th class="text-right">%</th>
                        </tr>
                    </thead>
                    <tbody>
                        ${carteira.map((c) => `
                            <tr>
                                <td>${c.classe}</td>
                                <td class="text-right">${formatBRL(c.valor)}</td>
                                <td class="text-right">${formatPercent(c.percentual)}</td>
                            </tr>
                        `).join('')}
                    </tbody>
                </table>
            </div>
        </section>

        <div class="home-evolucao">
            <section class="card card--banner-primary">
                <h2>Evolução Patrimonial</h2>
                <div class="home-evolucao__grafico">
                    <canvas id="evolucao-chart"></canvas>
                </div>
            </section>
            <aside class="card home-evolucao__lista">
                <ul>
                    ${[...evolucaoPatrimonial].reverse().map((item) => `
                        <li>
                            <span>${item.rotuloLista}</span>
                            <span>${formatBRL(item.valor)}</span>
                        </li>
                    `).join('')}
                </ul>
            </aside>
        </div>
    `;

    renderDonut(carteira);
    renderEvolucao(evolucaoPatrimonial);
}

function renderDonut(carteira) {
    const ctx = document.getElementById('carteira-donut');
    const cores = [readToken('--color-primary'), readToken('--color-primary-2')];
    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: carteira.map((c) => c.classe),
            datasets: [{
                data: carteira.map((c) => c.valor),
                backgroundColor: carteira.map((_, i) => cores[i % cores.length]),
                borderWidth: 0,
            }],
        },
        options: {
            cutout: '65%',
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { position: 'bottom' } },
        },
    });
}

function renderEvolucao(evolucao) {
    const ctx = document.getElementById('evolucao-chart');
    const corLinha = readToken('--color-primary-2');
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: evolucao.map((e) => e.rotuloGrafico),
            datasets: [{
                data: evolucao.map((e) => e.valor),
                borderColor: corLinha,
                backgroundColor: corLinha,
                tension: 0.35,
                fill: false,
                pointRadius: 3,
            }],
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                x: { ticks: { color: '#ffffff' }, grid: { color: 'rgba(255,255,255,0.15)' } },
                y: { ticks: { color: '#ffffff' }, grid: { color: 'rgba(255,255,255,0.15)' } },
            },
        },
    });
}

// ===== Extrato (F4) =====
async function bootstrapExtrato(cpfLogado) {
    const conteudo = document.getElementById('conteudo');
    conteudo.innerHTML = '<p class="muted">Carregando...</p>';

    let resposta;
    try {
        resposta = await fetch(`${API_BASE}/extrato/${cpfLogado}`);
    } catch {
        conteudo.innerHTML = '<p class="muted">Erro ao consultar. Verifique se o backend está em execução.</p>';
        return;
    }

    if (resposta.status === 404) {
        conteudo.innerHTML = '<p class="muted">CPF não encontrado.</p>';
        return;
    }

    if (!resposta.ok) {
        conteudo.innerHTML = '<p class="muted">Erro ao consultar o Extrato.</p>';
        return;
    }

    const extrato = await resposta.json();
    renderExtrato(conteudo, extrato);
}

function renderExtrato(conteudo, extrato) {
    const movs = extrato.movimentacoes;

    if (!movs || movs.length === 0) {
        conteudo.innerHTML = '<p class="muted">Nenhuma movimentação encontrada.</p>';
        return;
    }

    // Agrupamento por dataExtenso (chave literal — RF-011); ordem decrescente preservada do backend.
    const grupos = [];
    for (const m of movs) {
        const ultimo = grupos[grupos.length - 1];
        if (ultimo && ultimo.dataExtenso === m.dataExtenso) {
            ultimo.itens.push(m);
        } else {
            grupos.push({ dataExtenso: m.dataExtenso, itens: [m] });
        }
    }

    conteudo.innerHTML = grupos.map((g) => `
        <section class="card">
            <h2>${g.dataExtenso}</h2>
            <table class="table">
                <thead>
                    <tr>
                        <th></th>
                        <th>Movimentação</th>
                        <th>Produto</th>
                        <th>Instituição</th>
                        <th class="text-right">Quantidade</th>
                        <th class="text-right">Preço Unitário</th>
                        <th class="text-right">Valor Total</th>
                    </tr>
                </thead>
                <tbody>
                    ${g.itens.map((m) => `
                        <tr>
                            <td>${badgeNatureza(m.natureza)}</td>
                            <td>${m.tipo}</td>
                            <td>${m.produto}</td>
                            <td>${m.instituicao}</td>
                            <td class="text-right">${m.quantidade}</td>
                            <td class="text-right">${formatBRL(m.precoUnitario)}</td>
                            <td class="text-right">${formatBRL(m.valorTotal)}</td>
                        </tr>
                    `).join('')}
                </tbody>
            </table>
        </section>
    `).join('');
}

function badgeNatureza(natureza) {
    const classe = natureza === 'ENTRADA' ? 'badge--entrada' : 'badge--saida';
    return `<span class="badge ${classe}">${natureza}</span>`;
}
