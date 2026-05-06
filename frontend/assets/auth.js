export function setCpf(cpf) {
    sessionStorage.setItem('cpf', cpf);
}

export function getCpf() {
    return sessionStorage.getItem('cpf');
}

export function clearCpf() {
    sessionStorage.removeItem('cpf');
}

export function requireAuth() {
    if (!getCpf()) {
        window.location.href = 'login.html';
    }
}
