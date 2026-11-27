# Porcaro e Paladini · site institucional (prévia LRGZ)

Mesma identidade e formato da prévia pessoal do Marcos (azul-noite, gelo, vermelho-lacre; Newsreader + Geist; logo PP vetorizada), agora em abas para o escritório e a equipe.

**Referências de formato** (sites de advocacia e Provimento 205/2021 da OAB): áreas com o responsável, uma página por advogado com atuação e contato direto, credenciais no lugar de "resultados", dúvidas educativas respondidas por quem cuida da área, contato que leva ao advogado certo. Sem preço, sem promessa de resultado, sem caso concreto para captar cliente.

## Páginas
- `/` Home: hero (Porcaro | sócios de toga | Paladini), áreas resumidas, método "capa a capa", equipe, chamada.
- `/escritorio/` história, como trabalhamos, sede, fixo (32) 2020-1045, mapa.
- `/areas/` as 6 áreas com situações comuns e quem atende.
- `/equipe/` e `/equipe/<slug>/` página de cada advogado: trajetória, frase, tribuna/eventos, dúvidas que responde, WhatsApp e Instagram.
- `/tribuna/` fotos de júris, congressos e eventos.
- `/duvidas/` perguntas agrupadas por área.
- `/contato/` formulário → WhatsApp de quem cuida do assunto (aceita `?area=` e `?p=`), outros caminhos.

## Como gerar
Conteúdo em `tools/dados.py`, modelos em `tools/build.py`: `python -I tools/build.py` regrava todas as páginas. Fotos: `tools/prep.py` (hero espelhado de propósito: Lucas do lado de "Porcaro").

## Confirmado pelo Marcos (27/11)
- Endereço: Rua Alcir Pires Vermelho, 360, salas 201 e 202, São Francisco, Muriaé.
- Juiz de Fora: desconsiderar (saiu do site).
- Áreas: violência contra a mulher entra no criminal (vai para o Marcos); consumidor com a Raíssa; Vanessa só trabalho.
- OAB da Raíssa: OAB/MG 215.640. OAB da Vanessa: OAB/MG 242.323.
- Aghata, estagiária (OAB/MG 59.750-E): entra na Equipe com card próprio, sem página nem WhatsApp. Retrato original em `_ref/equipe/aghata/`.

## CONFIRMAR
- Thalya Souza: dados e foto direto com ela (pedir o número ao Marcos).
- Sobrenome da Aghata (no site aparece só "Aghata").
- Fotos do escritório: serão trocadas pelas que o escritório mandar.
