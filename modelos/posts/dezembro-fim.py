"""Encerramento "dá tempo.": papel claro com moldura, círculo azul no canto inferior esquerdo, o saco de dinheiro na mão do Noel
como adesivo (borda branca) sangrando pela direita e por baixo, frase, pílula CTA girada.
Imagem: elementos/senerine/saco-noel-adesivo.png. Gerar: python3 dezembro-fim.py && node ../render.mjs dezembro-fim.html saida 1080 1440 1 panorama"""
E_ = "../../elementos/"
CSS = r'''
* { box-sizing:border-box; margin:0; padding:0; }
body { width:1080px; height:1440px; overflow:hidden; position:relative; background:#f3f0e9; font-family:"Inter Tight",sans-serif; color:#121112; }
.a { position:absolute; white-space:nowrap; }
.tex { inset:0; width:1080px; height:1440px; object-fit:cover; mix-blend-mode:multiply; opacity:.5; z-index:12; pointer-events:none; }
.moldura { left:34px; top:34px; width:1012px; height:1372px; border:1.5px solid #3a3835; z-index:1; }
.top { font-family:"JetBrains Mono",monospace; font-size:22px; color:#2a2927; z-index:9; letter-spacing:.02em; }
.h { font-weight:800; font-size:232px; line-height:.86; letter-spacing:-.065em; text-transform:lowercase; z-index:5; }
.h i { font-family:"Instrument Serif",serif; font-weight:400; font-style:italic; letter-spacing:-.03em; font-size:1.08em; color:#0a63b2; }
.ponto { display:inline-block; width:.15em; height:.15em; border-radius:50%; background:radial-gradient(circle at 40% 38%, #8fd0ff, #3a9bf0 45%, #0a63b2); box-shadow:0 0 30px rgba(58,155,240,.85); margin-left:.05em; }
.frase { font-weight:600; font-size:56px; line-height:1.08; letter-spacing:-.035em; z-index:5; white-space:normal; width:600px; }
.frase em { font-style:normal; color:#0a63b2; }
.disco { left:-420px; top:700px; width:1060px; height:1060px; border-radius:50%; background:#0a63b2; z-index:2; }
.foto { left:150px; top:590px; width:1060px; z-index:4; filter:drop-shadow(0 26px 30px rgba(0,0,0,.35)); rotate:-3deg; }
.cta { z-index:8; rotate:-6deg; background:#f3f0e9; color:#121112; font-weight:800; font-size:42px; letter-spacing:-.03em; padding:20px 36px 24px 40px; border-radius:60px; display:flex; gap:16px; align-items:center; border:2.5px solid #121112; box-shadow:0 14px 28px -10px rgba(0,0,0,.5); }
.cta b { font-family:"JetBrains Mono",monospace; font-weight:500; }
.nota { font-family:"JetBrains Mono",monospace; font-size:26px; color:#f3f0e9; z-index:8; letter-spacing:.02em; rotate:-6deg; }
'''
E = [
 '<div class="a moldura"></div>',
 '<p class="a top" style="left:80px;top:78px">@senerine.dev</p>',
 '<p class="a top" style="right:92px;top:78px">08 / 08</p>',
 '<h1 class="a h" style="left:66px;top:170px">dá <i>tempo</i><span class="ponto"></span></h1>',
 '<p class="a frase" style="left:72px;top:470px">janeiro começa cheio ou vazio. <em>você escolhe agora.</em></p>',
 '<div class="a disco"></div>',
 f'<img class="a foto" src="{E_}senerine/saco-noel-adesivo.png">',
 '<div class="a cta" style="left:72px;top:1150px">me chama no direct <b>→</b></div>',
 '<p class="a nota" style="left:84px;top:1078px">Quem responde sou eu.</p>',
 f'<img class="a tex" src="{E_}texturas/papel-liso.png">',
]
html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="../../fontes/fontes.css"><style>{CSS}</style></head>
<body>{"".join(E)}<script>document.fonts.ready.then(() => document.body.dataset.ok = 1)</script></body></html>'''
open("dezembro-fim.html", "w").write(html)
