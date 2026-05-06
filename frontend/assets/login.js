import { setCpf } from './auth.js';

const form = document.getElementById('login-form');
const inputCpf = document.getElementById('cpf');
const erro = document.getElementById('login-erro');

form.addEventListener('submit', (event) => {
    event.preventDefault();
    erro.textContent = '';

    const cpfNormalizado = (inputCpf.value || '').replace(/\D/g, '');
    if (cpfNormalizado.length !== 11) {
        erro.textContent = 'CPF inválido';
        return;
    }

    setCpf(cpfNormalizado);
    window.location.href = 'index.html';
});
