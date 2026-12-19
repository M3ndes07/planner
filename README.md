# Planner — aplicativo de celular

Planner pessoal (estudos, dia a dia, corpo e mente, lazer, pessoas e sonhos, retrospectiva)
que se instala no celular como aplicativo e funciona sem internet.

## Onde ficam os dados

Os dados ficam **só no aparelho** (armazenamento do navegador). Não há servidor nem conta.
Faça backup de vez em quando em **Ajustes → Backup → Exportar dados (JSON)**. Para levar os
dados para outro aparelho, use **Importar arquivo JSON** lá.

A senha é só uma trava simples: o app guarda apenas o hash SHA-256 dela e não protege os dados de verdade.

## Publicar no GitHub Pages

1. No repositório, abra **Settings → Pages**.
2. Em **Build and deployment**, escolha **Deploy from a branch**, branch `main`, pasta `/ (root)` e salve.
3. Depois de um ou dois minutos, o endereço aparece no topo da página (algo como
   `https://SEU-USUARIO.github.io/planner/`).

## Instalar no celular

- **iPhone:** abra o endereço no **Safari** → **Compartilhar** → **Adicionar à Tela de Início**.
- **Android:** abra no **Chrome** → **⋮** → **Instalar aplicativo**.

## Atualizar o app

O `index.html` é gerado a partir da página do planner no Claude:

```bash
python3 ferramentas/gerar_app.py CAMINHO/DA/PAGINA.html
```

Depois de mudar qualquer arquivo, suba o número de `VERSAO` em `sw.js` (por exemplo
`planner-v2`) para que os aparelhos baixem a versão nova. Os dados de quem já usa o app não mudam.

## Arquivos

| Arquivo | Para que serve |
|---|---|
| `index.html` | O planner inteiro (HTML, CSS e JavaScript) |
| `manifest.webmanifest` | Nome, cores e ícones do aplicativo |
| `sw.js` | Guarda o app no aparelho para abrir sem internet |
| `icon-*.png`, `apple-touch-icon.png` | Ícones |
| `ferramentas/gerar_app.py` | Gera o `index.html` a partir da página do Claude |
