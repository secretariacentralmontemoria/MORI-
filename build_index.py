"""Gera index.html (V27) a partir da V26: só acrescenta 1 <link> e 5 <script src>. Nada mais é alterado."""
import sys, re
SRC = sys.argv[1]; OUT = sys.argv[2]; SEM_DADOS = '--sem-dados' in sys.argv  # variante para repositórios públicos
s = open(SRC, encoding='utf-8').read()
LINK = '<link rel="stylesheet" href="css/secretaria-extra.css">\n'
MODS = ['sec-core', 'sec-cartao', 'sec-presencas', 'sec-mensagens', 'sec-acta', 'sec-carta']
SCRIPTS = '\n'.join(f'<script type="text/x-mm-app" src="js/{m}.js"></script>' for m in MODS) + '\n'
if 'secretaria-extra.css' in s: sys.exit('já aplicado')
# o ficheiro tem '</body>' dentro de textos de impressão: usa-se o 1.º </head> e o ÚLTIMO </body> (os verdadeiros)
h = s.find('</head>'); b = s.rfind('</body>')
assert 0 < h < b, 'estrutura inesperada'
s = s[:b] + SCRIPTS + s[b:]
s = s[:h] + LINK + s[h:]
if SEM_DADOS:
    # Substitui a «semente» com os dados reais dos membros por uma semente vazia (estrutura igual, sem pessoas)
    import json, base64
    m = re.search(r'window\.MM_SEED_B64 = "([^"]+)"', s)
    seed = json.loads(base64.b64decode(m.group(1)).decode('utf-8'))
    vazio = {k: ([] if isinstance(v, list) else ({} if isinstance(v, dict) else v)) for k, v in seed.items()}
    vazio['geradoEm'] = ''
    novo = base64.b64encode(json.dumps(vazio, ensure_ascii=False).encode('utf-8')).decode()
    s = s.replace(m.group(1), novo, 1)
open(OUT, 'w', encoding='utf-8').write(s)
print('index.html gerado:', len(s), 'caracteres')
