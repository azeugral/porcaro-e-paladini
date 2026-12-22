# -*- coding: utf-8 -*-
"""Conteúdo do site institucional. Tudo aqui vem dos Instagrams e do site antigo (ver _ref/equipe/EQUIPE.md)."""

ESC = {
    'nome': 'Porcaro e Paladini',
    'oab': 'OAB/MG 860.119',
    'email': 'contato@porcaroepaladini.com.br',
    'fixo': '(32) 2020-1045', 'fixo_tel': '+553220201045', 'zap': '553220201045',
    'end1': 'Rua Alcir Pires Vermelho, 360 · salas 201 e 202',
    'end2': 'Bairro São Francisco · Muriaé (MG)',
    'mapa': 'Rua%20Alcir%20Pires%20Vermelho%2C%20360%2C%20S%C3%A3o%20Francisco%2C%20Muria%C3%A9%20MG',
}

# áreas: id, título, resumo do card, texto curto (celular), texto longo, situações, quem
AREAS = [
    ('juri', 'Tribunal do Júri',
     'Homicídio e crimes dolosos contra a vida: instrução, pronúncia e plenário, com a tese construída sobre a prova técnica.',
     'Instrução, pronúncia e plenário do Júri.',
     'Nos crimes dolosos contra a vida, quem julga é o povo. A defesa acompanha o processo desde a instrução, contesta a pronúncia e prepara o plenário com a prova técnica, a dinâmica dos fatos e a lógica da conduta humana. O Júri não se vence na fala: se vence na preparação.',
     ['Homicídio ou tentativa de homicídio', 'Pronúncia: quando o processo vai a júri', 'Plenário marcado', 'Recurso contra a decisão dos jurados'],
     ['marcos-paladini', 'lucas-porcaro']),
    ('criminal', 'Criminal',
     'Tráfico, organização criminosa, grandes operações e violência contra a mulher. Atuação desde a delegacia.',
     'Tráfico, organização criminosa e grandes operações.',
     'A melhor defesa começa antes do processo. O escritório atua desde a intimação na delegacia até os tribunais, em acusações de tráfico, associação e organização criminosa, grandes operações e crimes em que a prova digital decide o caso. Nos casos de violência contra a mulher, orienta e acompanha a vítima no pedido de medida protetiva e no processo.',
     ['Intimação para depor na delegacia', 'Busca e apreensão ou operação policial', 'Acusação de tráfico ou associação', 'Violência contra a mulher e medida protetiva'],
     ['marcos-paladini', 'lucas-porcaro']),
    ('prisoes', 'Prisões e execução penal',
     'Flagrante, custódia, preventiva e habeas corpus nos tribunais. Progressão de regime e benefícios de quem já cumpre pena.',
     'Flagrante, preventiva, habeas corpus e progressão.',
     'Quando alguém é preso, cada hora conta. A defesa vai à audiência de custódia, combate a preventiva sem fundamento concreto e leva o pedido de liberdade aos tribunais, inclusive em Brasília. Para quem já cumpre pena, acompanha progressão de regime, benefícios e incidentes da execução.',
     ['Prisão em flagrante e audiência de custódia', 'Prisão preventiva sem fundamento', 'Habeas corpus no TJ e no STJ', 'Progressão de regime e benefícios'],
     ['marcos-paladini', 'lucas-porcaro']),
    ('tributario', 'Penal tributário',
     'Crimes contra a ordem tributária, sonegação e apropriação indébita, com a defesa olhando o fisco e o processo penal ao mesmo tempo.',
     'Sonegação, apropriação indébita e crimes fiscais.',
     'Quando uma dívida com o fisco vira inquérito ou denúncia, a defesa precisa conhecer as duas pontas: o processo administrativo fiscal e o processo penal. O escritório atua em acusações de sonegação, apropriação indébita tributária e previdenciária e demais crimes contra a ordem tributária, para empresários, sócios e administradores.',
     ['Representação fiscal para fins penais', 'Acusação de sonegação fiscal', 'Apropriação indébita tributária ou previdenciária', 'Sócio ou administrador chamado a responder'],
     ['marcos-paladini', 'lucas-porcaro']),
    ('medico', 'Penal médico',
     'Defesa de médicos e profissionais de saúde acusados de crime ligado ao exercício da profissão, do inquérito ao conselho de classe.',
     'Defesa de médicos e profissionais de saúde.',
     'Quando um atendimento termina mal, o profissional de saúde pode passar a responder a inquérito, processo criminal e sindicância no conselho ao mesmo tempo. A defesa trabalha com o prontuário, a literatura médica e o apoio de assistente técnico para separar a complicação inerente ao tratamento da conduta culposa, e cuida para que o que se diz em uma esfera não prejudique a outra.',
     ['Acusação de lesão corporal ou homicídio culposo em atendimento', 'Intimação para depor sobre um caso clínico', 'Sindicância ou processo no conselho de classe', 'Prontuário, laudo e perícia médica no processo'],
     ['marcos-paladini', 'lucas-porcaro']),
    ('civel', 'Cível',
     'Direito civil em geral: família, consumidor, contratos, cobranças e indenizações.',
     'Família, consumidor, contratos e indenizações.',
     'O cível cobre a vida fora do processo criminal: família, consumo, contratos, cobranças e reparação de danos. Pensão, guarda, divórcio e união estável; cobrança indevida, nome negativado e produto com defeito; contrato descumprido e pedido de indenização. Cada caso conduzido com técnica, escuta e discrição.',
     ['Pensão, guarda, divórcio e união estável', 'Cobrança indevida ou nome negativado', 'Contrato descumprido', 'Indenização por dano material ou moral'],
     ['vanessa-dalapaula']),
    ('empresarial', 'Empresarial',
     'Assessoria a empresas e empresários: contratos, sociedade e questões do dia a dia do negócio.',
     'Contratos, sociedade e o dia a dia da empresa.',
     'A empresa precisa de advogado antes do problema. O escritório assessora empresas e empresários na elaboração e revisão de contratos, nas relações entre sócios e nas questões jurídicas do dia a dia do negócio, para que cada decisão seja tomada com segurança.',
     ['Elaboração e revisão de contratos', 'Relação entre sócios', 'Cobrança de clientes e fornecedores', 'Orientação jurídica para o negócio'],
     []),  # sem responsável definido: atende o escritório
    ('trabalho', 'Trabalho e previdenciário',
     'Rescisão, verbas, estabilidade e acidente de trabalho. Aposentadoria, auxílios e benefícios do INSS.',
     'Rescisão, verbas, estabilidade e acidente.',
     'Direitos de quem trabalha, do primeiro emprego à aposentadoria: verbas rescisórias, estabilidade da gestante, assédio, acidente de trabalho e equipamentos de proteção, horas extras e vínculo de emprego doméstico. No previdenciário, pedidos e revisões de aposentadoria, auxílio por incapacidade, pensão por morte e benefício assistencial (BPC/LOAS), no INSS e na Justiça.',
     ['Demissão sem receber a rescisão', 'Acidente de trabalho e falta de EPI', 'Aposentadoria: pedido, planejamento ou revisão', 'Benefício do INSS negado ou cortado'],
     ['vanessa-dalapaula']),
]
AREA = {a[0]: a for a in AREAS}

EQUIPE = [
 dict(slug='marcos-paladini', nome='Marcos Paladini', curto='Marcos', trat='Dr. Marcos', cargo='Sócio fundador', oab='OAB/MG 168.606 · OAB/RJ 253.421',
      card_area='Criminal, execução penal e Tribunal do Júri', socio=True,
      zap='5532984164303', ig='marcospaladiniadv', foto='marcos', areas=['juri', 'criminal', 'prisoes', 'tributario', 'medico'],
      lead='Advogado criminalista, defensor no Tribunal do Júri e sócio fundador do escritório.',
      bio=['Marcos Vinícius da Silva Paladini atua desde 2014 no Direito Criminal, na Execução Criminal e no Tribunal do Júri, em plenários de Minas Gerais e de outros estados.',
           'Fundou o Porcaro e Paladini em 2020 ao lado de Lucas Porcaro. Para ele, o Júri não aceita amadorismo: é a liberdade de alguém em jogo, e a defesa começa lendo cada folha do processo, de capa a capa, nos detalhes e nas entrelinhas.',
           'Fala sobre o Júri em congressos e para quem se prepara para o primeiro plenário, de Petrolina a Curitiba, e defende que o Júri não se vence na fala: se vence na preparação.'],
      frase='"Não tiramos leite de pedra: estudamos o processo, sabíamos os detalhes e as entrelinhas."',
      dados=['Pós-graduado em Ciências Penais e Segurança Pública, Instituto Rogério Greco',
             'Vice-presidente da Comissão de Direito Penal e Carcerário da 36ª Subseção da OAB/MG',
             'Membro da Comissão do Tribunal do Júri da OAB/MG',
             'Palestrante no Congresso 204 Anos do Tribunal do Júri (Curitiba, 2026)',
             'Júri Épico de Manaus, no Teatro Amazonas (2025)'],
      gal=['Palestra sobre o primeiro plenário do Júri · Petrolina (PE)', 'Imersão Criminal Player · Rio de Janeiro', 'Com a banca de defesa, de toga, antes do Júri', 'Na saída de mais um julgamento no TJRJ', 'Congresso 200 Anos do Tribunal do Júri', 'Confraria Criminal · Academia do Júri'],
      faq=[('criminal', 'Flagrante, preventiva e condenação são a mesma coisa?', 'Não. O flagrante é a prisão no momento do fato. A preventiva é uma medida cautelar e excepcional, que precisa de fundamento concreto. A condenação só vem ao final do processo, com contraditório e ampla defesa. Até lá, vale a presunção de inocência.'),
           ('prisoes', 'Viagem marcada pode justificar uma prisão preventiva?', 'Por si só, não. O juiz precisa apontar fatos objetivos de que existe risco real à aplicação da lei penal. Suposição de fuga não basta, e decisão sem fundamentação pode ser atacada.'),
           ('criminal', 'Vale procurar advogado ainda na fase de investigação?', 'Vale, e é quando a defesa mais rende. Esperar o Estado produzir todas as provas para só então reagir é o maior erro de quem é investigado. Com advogado desde o início, a defesa acompanha depoimentos, pede diligências e pode evitar que a investigação vire processo.'),
           ('criminal', 'O que mudou com a Lei Antifação?', 'A lei endureceu o tratamento de quem responde por organização criminosa: critérios de enquadramento, progressão de regime e bloqueio de bens. Por isso a análise de como a acusação foi enquadrada ficou ainda mais importante.')]),
 dict(slug='lucas-porcaro', nome='Lucas Porcaro', curto='Lucas', trat='Dr. Lucas', cargo='Sócio fundador', oab='OAB/MG 141.219',
      card_area='Criminal, tribunais superiores e Tribunal do Júri', socio=True,
      zap='5532988641234', ig='lucasporcaro', foto='lucas', areas=['juri', 'criminal', 'prisoes', 'tributario', 'medico'],
      lead='Advogado criminalista há mais de quinze anos, tribuno do Júri em vários estados e sócio fundador do escritório.',
      bio=['Lucas Napier Porcaro vem de uma família de advogados: a advocacia foi o ofício do avô e é a do pai, com mais de 45 anos de inscrição na OAB de Minas Gerais. Pós-graduado em Ciências Penais pela UFJF, é advogado criminalista há mais de quinze anos.',
           'Já ocupou a tribuna do Júri em vários estados, de Alagoas a Santa Catarina, e faz sustentações orais no Tribunal de Justiça de Minas Gerais e no Superior Tribunal de Justiça, inclusive em processos de grandes operações.',
           'Estuda a prova digital e a perícia, como as ERBs, que mostram por onde passou um celular, e defende que processo complexo pede assistente técnico ao lado da defesa. Em 2023 recebeu da Câmara Municipal de Muriaé a Comenda Dr. Ruy Barbosa, pelo trabalho prestado em Muriaé e região.'],
      frase='"A rainha de todas as provas, dentro do tribunal do júri: a lógica! A lógica da conduta humana!"',
      dados=['Pós-graduado em Ciências Penais, Universidade Federal de Juiz de Fora (UFJF)',
             'Comenda Dr. Ruy Barbosa, Câmara Municipal de Muriaé (2023)',
             'Banca de defesa do Júri Simulado, Congresso 203 Anos do Tribunal do Júri (2025)',
             'Palestras sobre advocacia criminal na Faminas, na Unopar e na Escola da Advocacia'],
      gal=['Na tribuna de defesa, em plenário do Júri', 'De toga, com o microfone, na defesa em plenário', 'Antes de mais uma sessão do Júri', 'Comenda Dr. Ruy Barbosa · Câmara Municipal de Muriaé (2023)', 'Congresso 203 Anos do Tribunal do Júri (2025)', 'Palestra sobre advocacia criminal para estudantes de Direito'],
      faq=[('criminal', 'O que é prova digital e por que ela pesa tanto?', 'Mensagens, localização do celular pelas antenas (ERBs), dados de aplicativos: hoje quase todo processo tem prova digital. Sem contestação técnica, a versão da acusação vira verdade. Quem conhece o tema questiona a origem, a precisão e a cadeia de custódia dessa prova.'),
           ('criminal', 'Por que contratar um assistente técnico no processo criminal?', 'Em casos complexos, com laudos, perícias ou crimes sexuais, o assistente técnico examina o trabalho da perícia oficial e aponta falhas que passariam despercebidas. É ele que dá à defesa condições de discutir a prova em pé de igualdade.'),
           ('juri', 'Alguém pode ser condenado "para servir de exemplo"?', 'Não. Condenação exige prova e certeza, como determina a lei. O clamor público e o que diz a imprensa não substituem a prova dos autos.'),
           ('juri', 'O jurado precisa explicar por que absolveu?', 'Não. No Júri existe o quesito genérico, "o jurado absolve o acusado?", e o jurado decide pela própria consciência, sem precisar fundamentar. Por isso a defesa fala à técnica e também ao senso de justiça de quem julga.')]),
 dict(slug='vanessa-dalapaula', nome='Vanessa Dala Paula', curto='Vanessa', trat='Dra. Vanessa', cargo='Advogada associada', oab='OAB/MG 242.323',
      card_area='Trabalho, previdenciário e cível', socio=False,
      zap='5532988920936', ig='vanessadalapaula.adv', foto='vanessa', areas=['trabalho', 'civel'],
      lead='Advogada trabalhista, previdenciária e cível, formada dentro do escritório.',
      bio=['Vanessa iniciou sua trajetória no Porcaro e Paladini como estagiária e recebeu a carteira da OAB em 2025, já integrada à equipe do escritório. Preza pelo atendimento próximo e pela comunicação clara.',
           'Pós-graduada em Direito e Processo do Trabalho, atua na área trabalhista em demandas envolvendo rescisões e verbas rescisórias, estabilidade da gestante, acidentes de trabalho e reconhecimento de vínculo de emprego.',
           'Pós-graduada também em Direito do Consumidor, atua na área Cível, especialmente em questões de família, relações de consumo, contratos e ações indenizatórias. Também exerce a advocacia correspondente, realizando audiências e diligências para outros escritórios e advogados.'],
      frase='"A advocacia me desafia, me ensina e me lembra diariamente o propósito que me trouxe até aqui."',
      dados=['Pós-graduada em Direito e Processo do Trabalho',
             'Pós-graduada em Direito do Consumidor',
             'Correspondente jurídica'],
      gal=['Dia da entrega da carteira da OAB (2025)', 'Na solenidade de entrega das carteiras da OAB', 'Com colegas na solenidade da OAB', 'No escritório', 'Rotina no escritório', 'Na sede do Porcaro e Paladini'],
      faq=[('trabalho', 'Fui mandado embora e não recebi nada. E agora?', 'A empresa tem até 10 dias depois do fim do contrato para pagar as verbas rescisórias: saldo de salário, aviso-prévio, férias com 1/3, 13º proporcional e FGTS com a multa, conforme o tipo de demissão. Ser demitido não significa abrir mão dos seus direitos.'),
           ('trabalho', 'Gestante pode ser demitida?', 'Sem justa causa, não. A gestante tem estabilidade desde a confirmação da gravidez até cinco meses depois do parto, e a licença-maternidade de 120 dias é garantida pela Constituição.'),
           ('trabalho', 'O uso de EPI é obrigatório?', 'É dever do empregador fornecer o equipamento de proteção e fiscalizar o uso, e direito do trabalhador recebê-lo. A falta de EPI pesa na responsabilidade da empresa quando acontece um acidente.'),
           ('trabalho', 'O INSS negou meu benefício. E agora?', 'A negativa não é o fim. Dá para recorrer no próprio INSS, em até 30 dias da ciência da decisão, ou levar o pedido à Justiça. O primeiro passo é entender o motivo da negativa: muitas vezes falta um documento, um laudo ou um período de contribuição que não foi considerado.'),
           ('trabalho', 'Cuidadora de idoso pode ser obrigada a cuidar da casa toda?', 'A função da cuidadora é auxiliar o idoso: higiene, alimentação, medicação e locomoção. Limpar a casa e cozinhar para todos pode configurar acúmulo ou desvio de função. E quem trabalha mais de dois dias por semana na mesma casa pode ter vínculo de emprego doméstico.')]),
 dict(slug='agatha-lima', nome='Ágatha Lima', curto='Ágatha', trat='Ágatha', cargo='Estagiária', oab='OAB/MG 59.750-E',
      card_area='9º período de Direito · FAMINAS', socio=False, estagiaria=True,
      zap='', ig='', foto='aghata', areas=[], lead='', bio=[], frase='', dados=[], gal=[], faq=[]),
]
PESSOA = {p['slug']: p for p in EQUIPE}

# fotos tiradas do site a pedido (slug, nº da foto em img/equipe/<slug>/gN.webp)
FORA = {('vanessa-dalapaula', 1)}
# fotos que entram na Tribuna (as mesmas de antes; as tiradas NÃO são substituídas)
TRIBUNA_MAX = {'vanessa-dalapaula': 4}

def fotos_de(p):
    '''[(n, legenda)] das fotos da pessoa que aparecem no site'''
    return [(n, c) for n, c in enumerate(p['gal'], 1) if (p['slug'], n) not in FORA]
ADV = [p for p in EQUIPE if not p.get('estagiaria')]
ESTAG = [p for p in EQUIPE if p.get('estagiaria')]

FAQ_ESC = [('escritorio', 'Vocês atendem fora de Muriaé?', 'Sim. A sede fica em Muriaé (MG), mas a equipe atua em todo o país, com júris, audiências e despachos em outros estados.'),
           ('escritorio', 'A família pode procurar o escritório por quem está preso?', 'Pode e costuma ser assim: quem está preso não consegue ligar. Um familiar faz o primeiro contato, conta o que sabe e a defesa vai atrás do processo.')]

TRIBUNA_EVENTOS = [
    ('2026', 'Marcos Paladini palestrante no Congresso 204 Anos do Tribunal do Júri · Curitiba (PR)'),
    ('2025', 'Banca de defesa do Júri Simulado, Congresso 203 Anos do Júri · Curitiba (PR)'),
    ('2025', 'Júri Épico de Manaus, no Teatro Amazonas · Manaus (AM)'),
    ('2025', 'Vanessa Dala Paula recebe a carteira da OAB'),
    ('2024', 'Palestra sobre advocacia criminal na Unopar · Muriaé (MG)'),
    ('2023', 'Comenda Dr. Ruy Barbosa a Lucas Porcaro · Câmara Municipal de Muriaé'),
    ('2023', 'Palestra sobre o primeiro plenário do Júri · Petrolina (PE)'),
    ('2023', 'Congresso 201 Anos do Tribunal do Júri'),
]
