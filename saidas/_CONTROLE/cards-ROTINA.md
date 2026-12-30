# Rotina das duas séries de card

Decidido por ele em **14/out/2026**.

## ⛔ As duas regras que não se quebram

1. **Frase do dia nunca repete.** Nenhuma frase pode sair duas vezes, em
   semana nenhuma. O registro de tudo que já foi está em
   `cards-frase-do-dia/ja-usadas.md`. **Conferir lá antes de montar a semana.**
2. **Foto do Provérbios nunca repete.** Cada mês tem a sua. O registro está em
   `cards-frases-proverbios-31/fotos-usadas.md`. **Conferir lá antes de
   aceitar a foto do mês.**

Se ele mandar uma frase ou uma foto que já saiu, **avisar na hora e pedir
outra.** Não publicar e corrigir depois.

## Frase do dia: frases novas **todo mês**, em lote

Uma frase **por dia, todos os dias, inclusive sábado e domingo** (desde 18/out/2026; antes era de segunda a sexta).
**Ele manda as frases em lote**, e
nenhuma delas pode ter saído antes.

**A foto:** até 7/11/2026, suéter preto apontando; de 8/11 a 2/12, terno azul de braços cruzados; **de 3/dez, uma
foto por semana**; **desde janeiro de 2027, uma foto diferente por dia**, com cor própria por dia (pedido dele em 30/dez;
molde em `cards-frase-do-dia/card-janeiro.html`, fotos em `cards-frase-do-dia/fotos-janeiro/`). Foto que já saiu não
volta. Detalhe no `README.md` da série.

**Agenda o mês inteiro de uma vez** (desde dezembro de 2026; antes era uma semana por vez): card no Instagram e Short
de 9 s no YouTube e no TikTok, tudo às 9h. Ele aprova os cards e as legendas antes de agendar.

**Quando pedir:** as frases e as fotos do mês seguinte, por volta do dia 20, pra virada de mês não abrir buraco.

## Provérbios 31: troca a **foto todo mês**

O card do dia 7 sai todo dia 7. **A foto muda todo mês.** As frases eram fixas, mas
em novembro de 2026 ele mandou um conjunto novo ("31 Dias de Sabedoria", o dia N é o
capítulo N de Provérbios). Na virada de mês, perguntar se vêm frases novas.

**Desde janeiro de 2027 sai como Reel de 9 s com música** (pedido dele em 30/dez): Instagram e YouTube 5h, TikTok
6h, um post por dia; capa própria por dia com o tema grande e uma cor só daquele dia; a música vai gravada no vídeo
(trilhas originais em `shorts-proverbios-janeiro/musica.py`). Em janeiro teve também um banner de abertura da série no
dia 1º às 4h45.

Então, virada de mês:
1. Ele manda a foto nova (e, se vierem, as frases novas)
2. Ela entra em `cards-frases-proverbios-31/assets/foto-01.jpg`
3. `node render.js` gera os 31 cards, com cores novas nas capas
4. Os vídeos saem da pasta `shorts-proverbios-<mês>/` (`montar.py`)
5. Agenda o mês inteiro

**Quando pedir:** por volta do dia 25, pra foto do mês seguinte. **Lembrar de
dizer quais ele já usou**, pra não mandar repetida.

Se vierem **várias fotos** no mesmo mês, melhor ainda: o script distribui em
rodízio e aí nem dentro do mês repete.

## A grade no Instagram e no TikTok

**Desde 19/out/2026 são 4 posts por dia no Instagram, todo dia** (decisão dele em 18/out). Os dois cards saem no
Instagram, no YouTube e no TikTok (não vão pro Facebook; o X está desligado desde 18/dez). O detalhe de cada rede fica em `_memoria/cronograma-de-postagens.md`.

| Hora | O quê |
|---|---|
| 05:00 | Provérbios do dia (Reel com música desde jan/2027) |
| 09:00 | frase do dia |
| 12:00 | reel novo |
| 18:00 | carrossel (era 20h até 21/out) |
