/* Service worker: guarda o app no aparelho para abrir sem internet.
   Ao mudar algum arquivo, suba o número da versão abaixo. */
const VERSAO = 'planner-v2';
const ARQUIVOS = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png', './apple-touch-icon.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSAO).then(c => c.addAll(ARQUIVOS)));
  self.skipWaiting();
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSAO).map(k => caches.delete(k)))));
  self.clients.claim();
});

self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET') return;
  // Página: tenta a internet primeiro (para pegar atualizações) e usa a cópia guardada sem conexão.
  if (r.mode === 'navigate') {
    e.respondWith(fetch(r).then(res => {
      const copia = res.clone(); caches.open(VERSAO).then(c => c.put('./index.html', copia)); return res;
    }).catch(() => caches.match('./index.html')));
    return;
  }
  // Ícones e fontes: usa a cópia guardada e atualiza em segundo plano.
  e.respondWith(caches.match(r).then(guardado => {
    const rede = fetch(r).then(res => {
      if (res.ok || res.type === 'opaque') { const copia = res.clone(); caches.open(VERSAO).then(c => c.put(r, copia)); }
      return res;
    }).catch(() => guardado);
    return guardado || rede;
  }));
});
