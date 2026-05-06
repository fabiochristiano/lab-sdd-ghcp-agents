export const API_BASE = 'http://localhost:8000/api';

export async function healthcheck() {
    const response = await fetch(API_BASE + '/health');
    return response.json();
}
