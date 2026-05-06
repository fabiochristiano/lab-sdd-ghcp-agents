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

// Renderização de Home (page === 'home') e Extrato (page === 'extrato')
// será entregue em F3 e F4. CPF logado disponível em `cpf`.
void cpf;
void page;
