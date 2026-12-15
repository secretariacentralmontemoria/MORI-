# Centro Monte Moriá — Sistema de Gestão (V27)

Novidades na aba **Secretaria** (sub-abas novas): **Cartão**, **Presenças**, **Acta** e **Carta de recomendação**.
Tudo o resto da V26 ficou igual. Os dados novos são guardados em `DB.secretaria.ext`, por isso entram nas cópias de segurança e importações que já existem.

## Estrutura

```
index.html                 V26 + 1 <link> e 6 <script src> (nada mais foi alterado)
index.sem-dados.html       igual, mas SEM a base de membros embutida (para repositórios públicos)
css/secretaria-extra.css   estilos (claro/escuro, telemóvel, impressão PVC e A4)
js/sec-core.js             núcleo: DOM seguro, validação, sanitização, Code 128, impressão, gerador de .docx
js/sec-cartao.js           sub-aba Cartão (PVC CR80, 85,6 × 54 mm, 300 dpi)
js/sec-presencas.js        sub-aba Presenças (nº do cartão/leitor USB, câmara, biometria WebAuthn, por nome)
js/sec-mensagens.js        Mensagens SMS/WhatsApp (ausências e aniversários) e modelos editáveis
js/sec-acta.js             sub-aba Acta (assuntos → classificação, ordem, numeração, Word/PDF)
js/sec-carta.js            sub-aba Carta de recomendação (casamento / apresentação como membro)
build_index.py             regenera o index.html a partir de uma V26 (opção --sem-dados)
.nojekyll  .gitignore
```

A ordem de carregamento é a do `index.html` (core primeiro). As sub-abas ligam-se à V26 por `V21.secTabs` e `V21.renderMais`, sem editar o código existente.

## Publicar no GitHub Pages

1. Crie o repositório e envie **todo o conteúdo desta pasta** (mantendo `css/` e `js/`).
2. Se o repositório for **público**, use `index.sem-dados.html` renomeado para `index.html` (ver «Privacidade»).
3. Settings → Pages → *Deploy from a branch* → `main` / `/ (root)`.
4. Abra o endereço `https://<utilizador>.github.io/<repositório>/`. O HTTPS é necessário para a câmara e para a biometria.

Já tem a V26 no repositório? Basta enviar `css/` e `js/` e acrescentar ao `index.html`:
`<link rel="stylesheet" href="css/secretaria-extra.css">` antes de `</head>` e, antes de `</body>`, os 6 `<script type="text/x-mm-app" src="js/....js"></script>` pela ordem acima.

## Privacidade (importante)

A V26 traz embutidos, no próprio `index.html`, os dados de ~595 membros (nomes, datas de nascimento, telefones, BI, disciplina). **Num repositório público, qualquer pessoa os pode ler.**
Use repositório privado, ou `index.sem-dados.html`: remove membros, disciplina, visitantes e finanças da «semente»; os dados reais entram depois por *Importar / cópia de segurança*, ficando só no navegador. Textos de exemplo no código (documento-padrão da Secretaria, relatório financeiro de exemplo) continuam lá: reveja-os antes de publicar.

## Limites a conhecer

- **SMS/WhatsApp**: o sistema gera as mensagens automaticamente (fila), mas uma página estática não envia sozinha. O envio é por um toque (WhatsApp `wa.me` ou aplicação de SMS do telemóvel) ou, opcionalmente, por um *gateway* HTTPS seu (POST JSON). Não guarde chaves secretas no sistema.
- **Biometria**: usa a impressão digital/rosto/PIN do dispositivo (passkey WebAuthn); a biometria fica no dispositivo e o sistema guarda só a chave pública e verifica a assinatura. Leitores USB de impressão digital não são suportados pelo navegador.
- **Câmara**: leitura por `BarcodeDetector` (Chrome/Edge). Noutros navegadores use um leitor USB/Bluetooth no campo «Nº do cartão».
- **Números de cartão**: no cadastro actual só 305 de 595 membros têm Nº de cartão e alguns repetem-se (ex.: «7280»). O cartão usa o Nº se for válido e único; senão um código derivado (`MM` + identificador). Repetidos pedem escolha do membro na leitura.

## Testes realizados

76 verificações automáticas em Chromium (presenças, biometria com autenticador virtual, câmara simulada, mensagens, acta, carta, cartão, permissões, modo escuro, telemóvel) e descodificação do código de barras com um leitor independente. Os `.docx` passam na validação OOXML e abrem no LibreOffice.
