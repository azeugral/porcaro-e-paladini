# -*- coding: utf-8 -*-
"""Gera todas as páginas do site institucional a partir de tools/dados.py.
Uso: python tools/build.py  (escreve index.html e as pastas de cada aba na raiz do site)"""
import os, sys, html, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dados import ESC, AREAS, AREA, EQUIPE, PESSOA, FAQ_ESC, TRIBUNA_EVENTOS, ADV, ESTAG, fotos_de, FORA, TRIBUNA_MAX

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
NOMES_AREA = {'juri': 'Tribunal do Júri', 'criminal': 'Criminal', 'prisoes': 'Prisões e execução', 'tributario': 'Penal tributário', 'medico': 'Penal médico',
              'civel': 'Cível', 'empresarial': 'Empresarial', 'trabalho': 'Trabalho e previdenciário', 'escritorio': 'Escritório'}
MENU = [('escritorio/', 'Escritório', 'escritorio'), ('areas/', 'Áreas de atuação', 'areas'), ('equipe/', 'Equipe', 'equipe'),
        ('tribuna/', 'Tribuna', 'tribuna'), ('duvidas/', 'Dúvidas', 'duvidas')]

def zap(p, msg=None):
    from urllib.parse import quote
    msg = msg or f'Olá! Vim pelo site do Porcaro e Paladini e gostaria de falar com {p["trat"]} sobre um caso.'
    return f'https://wa.me/{ESC["zap"]}?text={quote(msg)}'

def head(P, titulo, desc, pre=None):
    pre_l = f'<link rel="preload" href="{P}{pre}" as="image">\n' if pre else ''
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#0b1322">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{P}img/og.webp">
<link rel="icon" href="{P}img/icon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="{P}img/icon-180.png">
<link rel="preload" href="{P}fonts/newsreader.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{P}fonts/geist.woff2" as="font" type="font/woff2" crossorigin>
{pre_l}<link rel="stylesheet" href="{P}css/site.css?v=20261222">
</head>
<body>
'''

def nav(P, ativo):
    links = '\n'.join(f'    <a href="{P}{h}"{" aria-current=\"page\"" if k == ativo else ""}>{t}</a>' for h, t, k in MENU)
    gav = '\n'.join(f'  <a href="{P}{h}"{" aria-current=\"page\"" if k == ativo else ""}>{t}</a>' for h, t, k in MENU)
    return f'''
<header class="nav" id="topo">
  <a class="nav-marca" href="{P}" aria-label="Porcaro e Paladini, página inicial">
    <img src="{P}img/orn/pp-gelo.svg" alt="" class="nav-pp" width="40" height="38">
    <img src="{P}img/orn/escrita-forte-gelo.svg" alt="Porcaro e Paladini" class="nav-escrita" width="210" height="27">
  </a>
  <nav class="nav-links" aria-label="Páginas">
{links}
  </nav>
  <a class="btn btn-claro nav-cta" href="{P}contato/">Falar com o escritório</a>
  <button class="nav-menu" type="button" aria-expanded="false" aria-controls="gaveta"><span></span><span></span><span class="sr">Menu</span></button>
</header>
<div class="gaveta" id="gaveta" hidden>
  <a href="{P}">Início</a>
{gav}
  <a class="btn btn-claro" href="{P}contato/">Falar com o escritório</a>
</div>
<main>
'''

def rodape(P):
    eq = '\n'.join(f'    <li><a href="{P}equipe/{p["slug"]}/">{p["nome"]}</a> · {p["oab"] or "advogada"}</li>' for p in ADV)
    pags = ' · '.join(f'<a href="{P}{h}">{t}</a>' for h, t, k in MENU)
    return f'''</main>

<footer class="rodape">
  <img src="{P}img/orn/pp-gelo.svg" alt="" class="rod-pp" width="56" height="53">
  <img src="{P}img/orn/escrita-forte-gelo.svg" alt="Porcaro e Paladini" class="rod-escrita" width="260" height="33">
  <p class="rod-sub">Advocacia especializada · Sociedade de advogados {ESC["oab"]}</p>
  <ul class="rod-eq">
{eq}
  </ul>
  <p>{ESC["end1"]}<br>{ESC["end2"]} · <a href="tel:{ESC["fixo_tel"]}">{ESC["fixo"]}</a><br><a href="mailto:{ESC["email"]}">{ESC["email"]}</a></p>
  <p class="rod-pags">{pags} · <a href="{P}contato/">Contato</a></p>
  <p class="rod-lrgz">Site por <a href="https://lrgz.com.br">L R G Z</a></p>
</footer>

<div class="lb" id="lb" hidden role="dialog" aria-modal="true" aria-label="Foto ampliada">
  <button class="lb-x" type="button" aria-label="Fechar">Fechar</button>
  <figure><img alt=""><figcaption></figcaption></figure>
</div>

<script src="{P}js/main.js?v=20261222"></script>
</body>
</html>
'''

def topo(P, trilha, titulo, texto):
    tr = f'<a href="{P}">Início</a>' + ''.join(f' <span>/</span> <a href="{P}{h}">{t}</a>' if h else f' <span>/</span> {t}' for h, t in trilha)
    return f'''
<section class="topo-pag">
  <div class="nevoa" aria-hidden="true"><i></i><i></i><i></i></div>
  <div class="topo-in">
    <p class="trilha">{tr}</p>
    <h1>{titulo}</h1>
    <p class="topo-txt">{texto}</p>
  </div>
</section>
'''

def cta(P, titulo='Fale com o escritório', texto='Escolha o assunto e a mensagem sai pronta no WhatsApp do escritório, que encaminha ao advogado da área.', cls='escuro'):
    btn2 = 'btn-linha' if cls == 'escuro' else 'btn-linha-esc'
    btn1 = 'btn-claro' if cls == 'escuro' else 'btn-escuro'
    return f'''
<section class="sec {cls} cta">
  <img class="orn orn-pp-c" src="{P}img/orn/pp-{"gelo" if cls == "escuro" else "tinta"}.svg" alt="" aria-hidden="true">
  <div class="cab sobe">
    <h2>{titulo}</h2>
    <p>{texto}</p>
  </div>
  <div class="cta-bt sobe">
    <a class="btn {btn1}" href="{P}contato/">Enviar mensagem</a>
    <a class="btn {btn2}" href="https://wa.me/{ESC["zap"]}" target="_blank" rel="noopener">WhatsApp {ESC["fixo"]}</a>
  </div>
</section>
'''

def card_estag(P, p):
    return f'''    <div class="pessoa pessoa-estag sobe">
      <span class="pessoa-foto"><img src="{P}img/equipe/{p["foto"]}.webp" alt="Retrato de {p["nome"]}" width="800" height="1000"></span>
      <span class="pessoa-txt">
        <strong>{p["nome"]}</strong>
        <span class="pessoa-cargo">{p["cargo"]}</span>
        <span class="pessoa-area">{p["oab"]}<br>{p["card_area"].replace(" · ", "<br>")}</span>
      </span>
    </div>'''

def card_pessoa(P, p, tag='a'):
    return f'''    <a class="pessoa sobe" href="{P}equipe/{p["slug"]}/">
      <span class="pessoa-foto"><img src="{P}img/equipe/{p["foto"]}.webp" alt="Retrato de {p["nome"]}" width="800" height="1000"></span>
      <span class="pessoa-txt">
        <strong>{p["nome"]}</strong>
        <span class="pessoa-cargo">{"Sócio · " + p["oab"] if p["socio"] else "Advogada associada"}</span>
        <span class="pessoa-area">{p["card_area"]}</span>
        <span class="pessoa-ver">Ver perfil</span>
      </span>
    </a>'''

def grade_equipe(P):
    soc = '\n'.join(card_pessoa(P, p) for p in ADV if p['socio'])
    ass = '\n'.join(card_pessoa(P, p) for p in ADV if not p['socio'])
    est = '\n'.join(card_estag(P, p) for p in ESTAG)
    return f'''  <p class="eq-rot sobe">Sócios</p>
  <div class="eq eq-socios">
{soc}
  </div>
  <p class="eq-rot sobe">Associada</p>
  <div class="eq eq-assoc">
{ass}
  </div>
  <p class="eq-rot sobe">Estagiária</p>
  <div class="eq eq-estag">
{est}
  </div>'''

def quem_area(P, slugs):
    if not slugs:
        return f'<span>{ESC["nome"]}</span>'
    return ' · '.join(f'<span>{PESSOA[s]["curto"]}<b> {PESSOA[s]["nome"].split(" ", 1)[1]}</b></span>' for s in slugs)

def cards_areas(P):
    out = []
    for i, (aid, tit, res, curta, longo, sits, quem) in enumerate(AREAS, 1):
        out.append(f'''    <a class="area sobe" href="{P}areas/#{aid}">
      <span class="area-n">{i:02d}</span>
      <h3>{tit}</h3>
      <p class="area-txt"><span class="lg">{res}</span><span class="cu">{curta}</span></p>
      <p class="area-quem">{quem_area(P, quem)}</p>
    </a>''')
    return '\n'.join(out)

def faq_html(itens, quem=True):
    out = []
    for area, perg, resp, resp_por in itens:
        q = f'<p class="faq-quem">Responde: {resp_por}</p>' if quem and resp_por else ''
        out.append(f'    <details class="sobe"><summary><span><em>{NOMES_AREA[area]}</em>{perg}</span></summary><p>{resp}</p>{q}</details>')
    return '\n'.join(out)

def todas_faq():
    itens = []
    for p in EQUIPE:
        for a, q, r in p['faq']:
            itens.append((a, q, r, p['nome']))
    for a, q, r in FAQ_ESC:
        itens.append((a, q, r, 'Porcaro e Paladini'))
    return itens

DOMINIO = 'https://porcaroepaladini.com.br/'
PAGINAS = []

def grava(rel, conteudo):
    url = DOMINIO + rel.replace('index.html', '')
    PAGINAS.append(url)
    conteudo = conteudo.replace('<meta name="robots" content="noindex, nofollow">',
        f'<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">', 1)
    conteudo = re.sub(r'<meta property="og:image" content="(?:\.\./)*', f'<meta property="og:image" content="{DOMINIO}', conteudo, count=1)
    fp = os.path.join(RAIZ, rel)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8', newline='\n').write(conteudo)
    print('ok', rel)

CAPA = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'capa.html'), encoding='utf-8').read()

# ---------------- HOME ----------------
def home():
    P = ''
    fotos = [(s, 1) for s in ('marcos-paladini', 'lucas-porcaro', 'vanessa-dalapaula') if (s, 1) not in FORA]
    trib = '\n'.join(f'    <a class="ft sobe" href="tribuna/"><img src="img/equipe/{s}/g{n}.webp" alt="{PESSOA[s]["nome"]}: {e(PESSOA[s]["gal"][n-1])}" width="720" height="900"></a>' for s, n in fotos)
    return head(P, 'Porcaro e Paladini · Advocacia especializada · Muriaé (MG)',
                'Porcaro e Paladini Advocacia Especializada: criminal e Tribunal do Júri, penal tributário, penal médico, cível, empresarial, trabalho e previdenciário. Sede em Muriaé (MG), atuação em todo o Brasil.', 'img/og.webp') + nav(P, 'inicio') + f'''
<!-- HERO: a marca no eixo (logo + escrita), os quatro dados do escritório numa faixa de autos -->
<section class="hero hero-marca" aria-label="Porcaro e Paladini Advocacia Especializada">
  <div class="nevoa" aria-hidden="true"><i></i><i></i><i></i></div>
  <div class="hm-in">
    <p class="hm-kicker"><span><span class="k1">Advocacia especializada</span><span class="ksep"> · </span><span class="k2">Muriaé (MG) · desde 2020</span></span></p>
    <h1 class="hm-marca">
      <img class="hm-pp" src="img/orn/pp-gelo.svg" alt="" width="624" height="589">
      <img class="hm-escrita" src="img/orn/escrita-gelo.svg" alt="Porcaro e Paladini" width="1361" height="168">
    </h1>
    <p class="hm-frase">Uma equipe que estuda cada processo de capa a capa, nos detalhes e nas entrelinhas.</p>
    <div class="hm-botoes">
      <a class="btn btn-claro" href="contato/">Falar com o escritório</a>
      <a class="btn btn-linha" href="equipe/">Conhecer a equipe</a>
    </div>
    <ul class="hm-dados" aria-label="O escritório em quatro dados">
      <li><span class="fls">fls. 01</span><strong>Desde 2020</strong><span>Sede em Muriaé, atuação em todo o Brasil</span></li>
      <li><span class="fls">fls. 02</span><strong>Tribunal do Júri</strong><span>Banca de defesa em plenários de vários estados</span></li>
      <li><span class="fls">fls. 03</span><strong>Quatro frentes</strong><span>Criminal, cível, empresarial e trabalho</span></li>
      <li><span class="fls">fls. 04</span><strong>Comissões da OAB</strong><span>Tribunal do Júri, direito penal e carcerário</span></li>
    </ul>
  </div>
</section>

<section class="sec claro" id="atuacao">
  <img class="orn orn-esc-topo" src="img/orn/escrita-tinta.svg" alt="" aria-hidden="true">
  <div class="cab sobe">
    <h2>Áreas de atuação</h2>
    <p>Cada caso fica com quem vive aquela área no dia a dia. Do inquérito ao plenário, do contrato da empresa à aposentadoria no INSS.</p>
  </div>
  <div class="areas">
{cards_areas(P)}
  </div>
  <p class="mais sobe"><a class="lnk" href="areas/">Ver as áreas em detalhe</a></p>
</section>
{CAPA}
<section class="sec claro" id="equipe">
  <img class="orn orn-pp-dir" src="img/orn/pp-tinta.svg" alt="" aria-hidden="true">
  <div class="cab sobe">
    <h2>Quem cuida do seu caso</h2>
    <p>Dois sócios dedicados à defesa criminal e ao Júri, e uma equipe que cuida também do cível, do empresarial, do trabalho e do previdenciário.</p>
  </div>
{grade_equipe(P)}
</section>

<section class="sec escuro" id="tribuna">
  <div class="cab sobe">
    <h2>Na tribuna e nos congressos</h2>
    <p>Plenários do Júri, sustentações, congressos e a formação de novos advogados.</p>
  </div>
  <div class="grade{" g2" if len(fotos) == 2 else ""}">
{trib}
  </div>
  <p class="mais sobe"><a class="lnk lnk-claro" href="tribuna/">Ver todas as fotos e eventos</a></p>
</section>
''' + cta(P, cls='claro') + rodape(P)

# ---------------- ESCRITÓRIO ----------------
def escritorio():
    P = '../'
    return head(P, 'O escritório · Porcaro e Paladini', 'Porcaro e Paladini Advocacia: fundado em 2020 em Muriaé (MG) por Lucas Porcaro e Marcos Paladini. Sede, atendimento e como trabalhamos.') + nav(P, 'escritorio') + topo(P, [(None, 'Escritório')], 'O escritório', 'Fundado em 2020 por dois advogados criminalistas. Hoje, uma equipe que cuida também do cível, do empresarial, do trabalho e do previdenciário.') + f'''
<section class="sec claro">
  <img class="orn orn-esc-base" src="{P}img/orn/escrita-tinta.svg" alt="" aria-hidden="true">
  <div class="esc">
    <figure class="esc-foto sobe"><img src="{P}img/escritorio.webp" alt="Sala de reunião do escritório, com a toga pendurada" width="900" height="1125"></figure>
    <div class="esc-info sobe">
      <h2 class="h2-esq">Nossa história</h2>
      <p>O Porcaro e Paladini nasceu em 2020, da união de Lucas Porcaro e Marcos Paladini, dois advogados com a vida dedicada à defesa criminal e ao Tribunal do Júri. Lucas vem de uma família de advogados; Marcos, da tribuna do Júri desde 2014.</p>
      <p>A banca de defesa ganhou plenários em vários estados, congressos do Júri e os tribunais superiores. Com o tempo, a equipe cresceu e o escritório passou a atuar também no cível e no empresarial. A Dra. Vanessa Dala Paula, formada dentro do escritório, assumiu as causas trabalhistas e previdenciárias.</p>
      <p>Em 2024 o escritório se mudou para a sede atual, no Bairro São Francisco, em Muriaé, pensada para o conforto e a privacidade de quem chega.</p>
      <blockquote>"O tribunal do júri não permite amadorismo. É a vida humana em jogo, tratamos da liberdade."</blockquote>
    </div>
  </div>
</section>

<section class="sec escuro">
  <div class="cab sobe">
    <h2>Como trabalhamos</h2>
    <p>Do primeiro contato à última audiência, sempre com o advogado da área.</p>
  </div>
  <ol class="passos passos-esc">
    <li class="passo sobe"><span>01</span><strong>Primeiro contato</strong>Pelo WhatsApp ou pelo telefone do escritório, que encaminha ao advogado da área.</li>
    <li class="passo sobe"><span>02</span><strong>Leitura do caso</strong>Documentos e processo lidos de capa a capa, nos detalhes e nas entrelinhas.</li>
    <li class="passo sobe"><span>03</span><strong>Estratégia explicada</strong>Você entende o cenário, os riscos e o que pode ser feito.</li>
    <li class="passo sobe"><span>04</span><strong>Acompanhamento</strong>Presença em cada ato, da delegacia ao plenário, em todo o Brasil.</li>
  </ol>
</section>

<section class="sec claro" id="sede">
  <div class="cab sobe">
    <h2>A sede em Muriaé</h2>
    <p>Atendimento presencial com hora marcada, estacionamento no próprio prédio e atuação em todo o Brasil.</p>
  </div>
  <div class="trio">
    <figure class="sobe"><img src="{P}img/escritorio-2.webp" alt="Mesa de trabalho do escritório" width="900" height="1125"></figure>
    <figure class="sobe"><img src="{P}img/escritorio.webp" alt="Sala de reunião com a toga pendurada" width="900" height="1125"></figure>
    <figure class="sobe"><img src="{P}img/escritorio-3.webp" alt="Sala de espera do escritório" width="900" height="1125"></figure>
  </div>
  <div class="sede sobe">
    <ul class="contatos">
      <li><span>Endereço</span><p>{ESC["end1"]}<br>{ESC["end2"]}</p></li>
      <li><span>Registro</span><p>Sociedade de advogados · {ESC["oab"]}</p></li>
      <li><span>Telefone</span><a class="lnk" href="tel:{ESC["fixo_tel"]}">{ESC["fixo"]}</a></li>
      <li><span>WhatsApp</span><a class="lnk" href="https://wa.me/{ESC["zap"]}" target="_blank" rel="noopener">{ESC["fixo"]}</a></li>
      <li><span>E-mail</span><a class="lnk" href="mailto:{ESC["email"]}">{ESC["email"]}</a></li>
    </ul>
    <div class="mapa">
      <iframe title="Mapa do escritório em Muriaé" src="https://maps.google.com/maps?q={ESC["mapa"]}&z=16&output=embed" referrerpolicy="no-referrer-when-downgrade"></iframe>
    </div>
  </div>
</section>
''' + cta(P) + rodape(P)

# ---------------- ÁREAS ----------------
def areas():
    P = '../'
    blocos = []
    for i, (aid, tit, res, curta, longo, sits, quem) in enumerate(AREAS, 1):
        sl = ''.join(f'<li>{s}</li>' for s in sits)
        qm = '\n'.join(f'''        <a class="quem" href="{P}equipe/{s}/"><img src="{P}img/equipe/{PESSOA[s]["foto"]}.webp" alt="" width="800" height="1000"><span><strong>{PESSOA[s]["nome"]}</strong>{PESSOA[s]["cargo"]}</span></a>''' for s in quem)
        if not quem:
            qm = f'''        <a class="quem quem-esc" href="{P}escritorio/"><img src="{P}img/orn/pp-tinta.svg" alt="" width="56" height="53"><span><strong>{ESC["nome"]}</strong>Equipe do escritório</span></a>'''
        blocos.append(f'''  <article class="bloco sobe" id="{aid}">
    <div class="bloco-txt">
      <span class="area-n">{i:02d}</span>
      <h2>{tit}</h2>
      <p>{longo}</p>
      <ul class="sits">{sl}</ul>
    </div>
    <div class="bloco-quem">
      <p class="bloco-rot">Quem atende</p>
{qm}
      <a class="btn btn-escuro btn-largo" href="{P}contato/?area={aid}">Falar sobre {tit.lower() if aid not in ("juri",) else "Tribunal do Júri"}</a>
    </div>
  </article>''')
    return head(P, 'Áreas de atuação · Porcaro e Paladini', 'Tribunal do Júri, criminal, prisões e execução penal, penal tributário, penal médico, cível, empresarial, trabalho e previdenciário. Cada área com o advogado responsável.') + nav(P, 'areas') + topo(P, [(None, 'Áreas de atuação')], 'Áreas de atuação', 'Oito frentes, cada uma com quem vive aquela área no dia a dia.') + f'''
<section class="sec claro">
  <nav class="atalhos sobe" aria-label="Áreas">{"".join(f'<a href="#{a[0]}">{a[1]}</a>' for a in AREAS)}</nav>
  <div class="blocos">
{chr(10).join(blocos)}
  </div>
</section>
''' + cta(P) + rodape(P)

# ---------------- EQUIPE ----------------
def equipe():
    P = '../'
    return head(P, 'Equipe · Porcaro e Paladini', 'Conheça os advogados do Porcaro e Paladini: Marcos Paladini, Lucas Porcaro e Vanessa Dala Paula.') + nav(P, 'equipe') + topo(P, [(None, 'Equipe')], 'Equipe', 'Dois sócios dedicados à defesa criminal e ao Júri, e uma equipe que cuida também do cível, do empresarial, do trabalho e do previdenciário.') + f'''
<section class="sec claro">
  <img class="orn orn-pp-dir" src="{P}img/orn/pp-tinta.svg" alt="" aria-hidden="true">
{grade_equipe(P)}
</section>
''' + cta(P) + rodape(P)

def pessoa(p):
    P = '../../'
    s = p['slug']
    n = len(p['gal'])
    gal = '\n'.join(f'    <button class="ft sobe" type="button" data-legenda="{e(c)}"><img src="{P}img/equipe/{s}/g{i}.webp" alt="{e(p["nome"] + ": " + c)}" width="720" height="900"></button>' for i, c in fotos_de(p))
    bio = '\n'.join(f'      <p>{b}</p>' for b in p['bio'])
    dd = '\n'.join(f'        <li>{d}</li>' for d in p['dados'])
    ar = ''.join(f'<a href="{P}areas/#{a}">{AREA[a][1]}</a>' for a in p['areas'])
    fq = faq_html([(a, q, r, None) for a, q, r in p['faq']], quem=False)
    outros = '\n'.join(card_pessoa(P, o) for o in ADV if o['slug'] != s)
    oab = f'<span class="pt-oab">{p["oab"]}</span>' if p['oab'] else ''
    return head(P, f'{p["nome"]} · {p["cargo"]} · Porcaro e Paladini', f'{p["nome"]}, {p["cargo"].lower()} do Porcaro e Paladini. {p["lead"]}', f'img/equipe/{p["foto"]}.webp') + nav(P, 'equipe') + f'''
<section class="topo-pag topo-pessoa">
  <div class="nevoa" aria-hidden="true"><i></i><i></i><i></i></div>
  <div class="pt">
    <figure class="pt-foto"><img src="{P}img/equipe/{p["foto"]}.webp" alt="Retrato de {p["nome"]}" width="800" height="1000"></figure>
    <div class="pt-txt">
      <p class="trilha"><a href="{P}">Início</a> <span>/</span> <a href="{P}equipe/">Equipe</a> <span>/</span> {p["curto"]}</p>
      <p class="pt-cargo">{p["cargo"]}{oab}</p>
      <h1>{p["nome"]}</h1>
      <p class="topo-txt">{p["lead"]}</p>
      <div class="pt-areas">{ar}</div>
      <div class="pt-bt">
        <a class="btn btn-claro" href="{zap(p)}" target="_blank" rel="noopener">Falar com {p["trat"]}</a>
        <a class="btn btn-linha" href="https://www.instagram.com/{p["ig"]}/" target="_blank" rel="noopener">@{p["ig"]}</a>
      </div>
    </div>
  </div>
</section>

<section class="sec claro">
  <img class="orn orn-pp-dir" src="{P}img/orn/pp-tinta.svg" alt="" aria-hidden="true">
  <div class="traj">
    <div class="traj-txt sobe">
      <h2 class="h2-esq">Trajetória</h2>
{bio}
    </div>
    <div class="traj-lado sobe">
      <blockquote>{p["frase"]}</blockquote>
      <ul class="dados">
{dd}
      </ul>
    </div>
  </div>
</section>

<section class="sec escuro">
  <div class="cab sobe">
    <h2>Na tribuna e nos eventos</h2>
  </div>
  <div class="grade{" g6" if n == 6 else ""}">
{gal}
  </div>
</section>

<section class="sec claro">
  <div class="cab sobe">
    <h2>Dúvidas que {p["curto"]} responde</h2>
    <p>Perguntas que chegam ao escritório, respondidas por quem cuida da área.</p>
  </div>
  <div class="faq faq-claro">
{fq}
  </div>
  <div class="cta-bt sobe">
    <a class="btn btn-escuro" href="{zap(p)}" target="_blank" rel="noopener">Falar com {p["trat"]} no WhatsApp</a>
  </div>
</section>

<section class="sec escuro">
  <div class="cab sobe">
    <h2>Conheça também</h2>
  </div>
  <div class="eq eq-outros">
{outros}
  </div>
</section>
''' + rodape(P)

# ---------------- TRIBUNA ----------------
def tribuna():
    P = '../'
    ordem = []
    for i in range(6):
        for p in EQUIPE:
            n = i + 1
            if n <= len(p['gal']) and n <= TRIBUNA_MAX.get(p['slug'], 6) and (p['slug'], n) not in FORA:
                ordem.append((p, n))
    fts = '\n'.join(f'    <button class="ft sobe" type="button" data-legenda="{e(p["nome"] + " · " + p["gal"][i-1])}"><img src="{P}img/equipe/{p["slug"]}/g{i}.webp" alt="{e(p["nome"] + ": " + p["gal"][i-1])}" width="720" height="900"></button>' for p, i in ordem)
    ev = '\n'.join(f'    <li><span>{a}</span>{t}</li>' for a, t in TRIBUNA_EVENTOS)
    return head(P, 'Tribuna e eventos · Porcaro e Paladini', 'Plenários do Júri, congressos, palestras e homenagens da equipe do Porcaro e Paladini.') + nav(P, 'tribuna') + topo(P, [(None, 'Tribuna')], 'Na tribuna e nos congressos', 'Plenários do Júri, sustentações, congressos, palestras e a formação de novos advogados.') + f'''
<section class="sec escuro">
  <div class="grade{" g6" if len(ordem) % 3 == 0 else ""}">
{fts}
  </div>
  <ul class="eventos sobe">
{ev}
  </ul>
</section>
''' + cta(P, cls='claro') + rodape(P)

# ---------------- DÚVIDAS ----------------
def duvidas():
    P = '../'
    itens = todas_faq()
    grupos = []
    for k in ['juri', 'criminal', 'prisoes', 'tributario', 'medico', 'civel', 'empresarial', 'trabalho', 'escritorio']:
        g = [i for i in itens if i[0] == k]
        if not g: continue
        grupos.append(f'  <h2 class="faq-grupo sobe" id="d-{k}">{NOMES_AREA[k]}</h2>\n  <div class="faq">\n{faq_html(g)}\n  </div>')
    return head(P, 'Dúvidas frequentes · Porcaro e Paladini', 'Dúvidas sobre prisão, Tribunal do Júri, prova digital, rescisão trabalhista, benefícios do INSS e mais, respondidas pela equipe do Porcaro e Paladini.') + nav(P, 'duvidas') + topo(P, [(None, 'Dúvidas')], 'Dúvidas frequentes', 'As perguntas que mais chegam ao escritório, respondidas por quem cuida de cada área.') + f'''
<section class="sec escuro sec-duvidas">
{chr(10).join(grupos)}
  <p class="aviso sobe">Respostas de caráter informativo. Cada caso depende dos próprios fatos e documentos.</p>
</section>
''' + cta(P, cls='claro') + rodape(P)

# ---------------- CONTATO ----------------
def contato():
    P = '../'
    chips = []
    for aid, tit, *_r in AREAS:
        quem = (AREA[aid][6] or [''])[0]
        chips.append(f'        <label><input type="radio" name="area" value="{tit}" data-a="{aid}" data-p="{quem}"{" checked" if aid == "criminal" else ""}><span>{tit}</span></label>')
    ops = '\n'.join(f'          <option value="{p["slug"]}">{p["nome"]}</option>' for p in ADV)
    perfis = '\n'.join(f'      <li><a href="{zap(p)}" target="_blank" rel="noopener"><img src="{P}img/equipe/{p["foto"]}.webp" alt="" width="800" height="1000"><span><strong>{p["nome"]}</strong>Pelo WhatsApp do escritório</span></a></li>' for p in ADV)
    eq_json = '{' + ','.join(f'"{p["slug"]}":{{"zap":"{p["zap"]}","trat":"{p["trat"]}","nome":"{p["nome"]}"}}' for p in ADV) + '}'
    return head(P, 'Contato · Porcaro e Paladini', 'Fale com o Porcaro e Paladini pelo WhatsApp e telefone (32) 2020-1045. Rua Alcir Pires Vermelho, 360, Muriaé (MG).') + nav(P, 'contato') + topo(P, [(None, 'Contato')], 'Fale com o escritório', 'Escolha o assunto e a mensagem sai pronta no WhatsApp do escritório, que encaminha a quem cuida dele. Conte o essencial; os detalhes ficam para a conversa.') + f'''
<section class="sec claro" id="contato">
  <img class="orn orn-pp-esq" src="{P}img/orn/pp-tinta.svg" alt="" aria-hidden="true">
  <img class="orn orn-pp-dir2" src="{P}img/orn/pp-tinta.svg" alt="" aria-hidden="true">
  <form class="form sobe" id="form" novalidate data-eq='{eq_json}' data-zap="{ESC["zap"]}">
    <div class="campo">
      <label for="f-nome">Seu nome</label>
      <input id="f-nome" name="nome" type="text" autocomplete="name" required>
      <p class="erro" hidden>Escreva o seu nome para a mensagem sair completa.</p>
    </div>
    <fieldset class="campo">
      <legend>Qual é o assunto</legend>
      <div class="chips seis">
{chr(10).join(chips)}
      </div>
    </fieldset>
    <div class="duas">
      <div class="campo">
        <label for="f-quem">Falar com</label>
        <select id="f-quem" name="quem">
          <option value="">Quem cuida do assunto</option>
{ops}
        </select>
      </div>
      <div class="campo">
        <label for="f-urg">Urgência</label>
        <select id="f-urg" name="urg">
          <option>Preciso falar hoje</option>
          <option>Nesta semana</option>
          <option>Só quero entender o caso</option>
        </select>
      </div>
    </div>
    <div class="campo">
      <label for="f-cidade">Cidade ou comarca</label>
      <input id="f-cidade" name="cidade" type="text" autocomplete="address-level2">
    </div>
    <div class="campo">
      <label for="f-txt">Conte o essencial</label>
      <textarea id="f-txt" name="txt" rows="4" placeholder="O que aconteceu, quando, e se já existe número de processo."></textarea>
    </div>
    <p class="destino">A mensagem vai para o WhatsApp do escritório, aos cuidados de <strong id="destino">Marcos Paladini</strong></p>
    <button class="btn btn-escuro btn-largo" type="submit">Enviar pelo WhatsApp</button>
    <p class="form-nota">A mensagem abre no seu WhatsApp para você revisar antes de enviar.</p>
  </form>
</section>

<section class="sec escuro">
  <div class="cab sobe">
    <h2>Outros caminhos</h2>
    <p>Prefere ligar ou já sabe com quem quer falar?</p>
  </div>
  <ul class="direto sobe">
{perfis}
  </ul>
  <ul class="contatos contatos-esc sobe">
    <li><span>Telefone e WhatsApp</span><a href="tel:{ESC["fixo_tel"]}">{ESC["fixo"]}</a></li>
    <li><span>E-mail</span><a href="mailto:{ESC["email"]}">{ESC["email"]}</a></li>
    <li><span>Endereço</span><p>{ESC["end1"]} · {ESC["end2"]}</p></li>
    <li><span>Registro</span><p>Sociedade de advogados · {ESC["oab"]}</p></li>
  </ul>
</section>
''' + rodape(P)

CAPA_SRC = None
if __name__ == '__main__':
    grava('index.html', home())
    grava('escritorio/index.html', escritorio())
    grava('areas/index.html', areas())
    grava('equipe/index.html', equipe())
    for p in ADV:
        grava(f'equipe/{p["slug"]}/index.html', pessoa(p))
    grava('tribuna/index.html', tribuna())
    grava('duvidas/index.html', duvidas())
    grava('contato/index.html', contato())
    open(os.path.join(RAIZ, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'  <url><loc>{u}</loc></url>\n' for u in PAGINAS) + '</urlset>\n')
    open(os.path.join(RAIZ, 'robots.txt'), 'w', encoding='utf-8', newline='\n').write(
        f'User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {DOMINIO}sitemap.xml\n')
    print('ok sitemap.xml + robots.txt')
