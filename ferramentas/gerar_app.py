"""Gera o index.html do aplicativo de celular a partir da página do planner.

Uso:  python3 ferramentas/gerar_app.py CAMINHO/DA/PAGINA.html
A página de origem é a mesma do planner no Claude; aqui ela ganha o manifesto,
o service worker (para abrir sem internet) e os textos de "salvo no aparelho".
"""
import sys, pathlib

origem = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
raiz = pathlib.Path(__file__).resolve().parent.parent

def troca(texto, antigo, novo):
    assert texto.count(antigo) == 1, f"não achei: {antigo[:60]}"
    return texto.replace(antigo, novo)

s = origem
s = troca(s, "<title>Minha Rotina</title>", "<title>Planner</title>")
s = troca(s, '<meta name="theme-color" content="#7a2048">', """<meta name="theme-color" content="#7a2048">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Planner">""")
s = troca(s, "setSync('Salvo só neste navegador.')", "setSync('📱 Salvo neste aparelho. Faça backup em Ajustes.')")
s = troca(s, "document.title=T.end?`${mmss(s)} · ${MODES[T.mode][0]}`:'Minha Rotina';", "document.title=T.end?`${mmss(s)} · ${MODES[T.mode][0]}`:'Planner';")

APP = r"""<script>
/* ---------- aplicativo de celular (PWA) ---------- */
let instalar=null; // convite de instalação do Android/Chrome
const instalado=()=>matchMedia('(display-mode: standalone)').matches||navigator.standalone===true;
window.APPCARD=()=>(instalado()
  ?'<p class="small">✅ Você está usando o planner como aplicativo.</p>'
  :(instalar?'<button class="btn pri" data-pwa>⬇ Instalar aplicativo</button>':'')+
   '<p class="small">📱 <b>iPhone:</b> no Safari, toque em <b>Compartilhar</b> → <b>Adicionar à Tela de Início</b>.<br>🤖 <b>Android:</b> no Chrome, toque em <b>⋮</b> → <b>Instalar aplicativo</b>.</p>')
  +'<p class="small mut">Os dados deste aplicativo ficam <b>só neste aparelho</b>. Exporte um backup de vez em quando aqui embaixo: se o app ou os dados do navegador forem apagados, os registros vão junto.</p>';
addEventListener('beforeinstallprompt',e=>{e.preventDefault();instalar=e;const b=document.getElementById('instApp');if(b)b.style.display='';refresh()});
addEventListener('appinstalled',()=>{instalar=null;const b=document.getElementById('instApp');if(b)b.style.display='none';refresh()});
document.addEventListener('click',async e=>{if(e.target.closest('[data-pwa],#instApp')&&instalar){instalar.prompt();await instalar.userChoice.catch(()=>{});instalar=null;document.getElementById('instApp').style.display='none';refresh()}});
if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));
navigator.storage?.persist?.().catch(()=>{}); // pede para o navegador não apagar os dados
</script>
</body>"""
s = troca(s, "</body>", APP)
(raiz / "index.html").write_text(s, encoding="utf-8")
print("index.html gerado")
