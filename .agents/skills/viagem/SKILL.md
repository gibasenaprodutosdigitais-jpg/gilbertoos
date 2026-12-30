---
name: viagem
description: >
  Agente de viagens do Gilberto. Cota a passagem mais barata comparando
  companhias e portais (Decolar, MaxMilhas, 123Milhas, ViajaNet, Kiwi,
  Booking, site da própria companhia e outros), e hotel, Airbnb e casa de
  temporada, no Brasil e fora. Entrega o mais barato, o mais prático e o
  melhor custo-benefício, com o site onde comprar. Use quando ele disser
  "/viagem", "cota uma passagem", "quanto está a passagem pra", "procura
  hotel", "acha um Airbnb", "quero viajar pra", "cotação de viagem".
---

# /viagem — cotação de passagem e hospedagem

Pedido dele em 20/dez/2026: "um agente de viagens que cote as passagens mais
baratas em todos os portais, e também hotéis e Airbnb, no Brasil e fora".

Esta skill é ferramenta pessoal dele, não conteúdo. Não vira post.

## De onde vem o preço (testado em 20/dez/2026)

- **Voo e hotel:** pelo SerpApi, que lê o Google Voos e o Google Hotéis. O
  Google junta as companhias e os portais, então um mesmo voo aparece com o
  preço de cada site (no teste, Azul R$ 390 no site dela e R$ 319 na Decolar).
  Motor: `scripts/viagem.py`.
- **Airbnb:** a página de busca do Airbnb abre pelo agente `web-fetch` e mostra
  o preço total real. Grátis, não gasta busca.
- **Não abrem pra leitura direta** (testado): Google Voos, Decolar, Skyscanner,
  Kayak, Momondo, Kiwi, MaxMilhas, Booking, Trivago, Hoteis.com. Não tentar de
  novo pelo `web-fetch`: o preço deles chega pelo SerpApi.
- **Particulares** (dono direto, OLX, grupo de Facebook, milha de pessoa
  física): quase sempre fechados. Pode tentar uma busca na internet quando ele
  pedir, mas dizer que não há garantia.

**O código do SerpApi fica só no notebook**, em `~/.config/gilbertoos/serpapi_key`,
nunca no repositório. No celular o código não existe: o script responde
`SEM_CHAVE` e aí vale o **modo links** (mais abaixo).

**Saldo:** plano grátis, 250 buscas por mês (renova todo mês). Cada comando do
script gasta 1, menos `saldo`. Uma cotação completa gasta de 5 a 8. Rodar
`python3 scripts/viagem.py saldo` no começo; se sobrar menos de 30, avisar.

## 1. Entender o pedido

O que precisa (perguntar só o que faltar, uma pergunta por vez, simples):

1. **Destino.**
2. **Datas** de ida e volta (ou só ida). Se ele disser "por volta de", tratar
   como data flexível.
3. **Quantas pessoas** (adultos e crianças).
4. **O que cotar:** só voo, só hospedagem, ou os dois. Se não disser, cotar os
   dois.

**Origem:** se ele não disser, assumir **Belo Horizonte (Confins e Pampulha,
`CNF,PLU`)** e escrever isso na resposta, pra ele corrigir se for outro lugar.

Preferências que ele pode falar e que mudam a busca: voo direto, classe
executiva, número de estrelas, nota mínima, bairro, hotel ou casa.

Usar código de aeroporto (IATA). Cidade com mais de um aeroporto: passar
todos separados por vírgula (São Paulo `GRU,CGH,VCP`; Rio `GIG,SDU`; Londres
`LHR,LGW,STN,LTN`; Nova York `JFK,EWR,LGA`; Paris `CDG,ORY`). Datas no
formato `AAAA-MM-DD`. **Conferir que a data não passou** (ver o dia de hoje).

## 2. Voo

```bash
python3 scripts/viagem.py voo --de CNF,PLU --para LIS --ida 2027-03-10 --volta 2027-03-20 --adultos 2
```

- Sai ordenado do mais barato, com companhia, horário, duração e paradas, e o
  **termômetro do Google** (se o preço está barato, normal ou caro pra rota).
- **Ida e volta:** a primeira lista é a ida, com o preço do pacote ida+volta.
  Pegar o `token_volta` da opção escolhida (normalmente a mais barata; se ela
  tiver escala longa, também a mais rápida de preço próximo) e rodar
  `volta ... --token TOKEN` com os mesmos dados.
- **Comparar os portais:** com o `token_portais` do voo escolhido (aparece na
  lista da volta, ou direto na lista de só ida), rodar `portais ... --token
  TOKEN`. É isso que mostra o mesmo voo na Decolar, MaxMilhas, 123Milhas,
  ViajaNet, companhia aérea etc. Fazer pelo menos pro voo mais barato.
- **Data flexível:** repetir `voo` com 1 ou 2 dias antes e depois (cada um é
  uma busca). Só quando ele disse que a data é flexível ou o termômetro diz CARO.
- Classe: `--classe executiva`. Só direto: `--direto`.

## 3. Hospedagem

**Hotel:**
```bash
python3 scripts/viagem.py hotel --onde "Lisboa" --entrada 2027-03-11 --saida 2027-03-20 --adultos 2 --estrelas 3,4,5 --nota 8
```
Sem filtro, o mais barato costuma ser albergue. Se ele não disser, usar
`--estrelas 3,4,5 --nota 8` (nota 4,0 pra cima). `--nota`: 7 = 3,5+, 8 = 4,0+,
9 = 4,5+. Pros 2 ou 3 melhores, rodar `hotel-portais ... --token TOKEN` pra
ver o preço do mesmo hotel em cada site (Booking, Hoteis.com, Decolar, site do
próprio hotel).

**Casa ou apartamento de temporada** (Booking, Vrbo e outros, pelo Google):
o mesmo comando com `--temporada` (sem `--estrelas`).

**Airbnb** (grátis): mandar o agente `web-fetch` ler
`https://www.airbnb.com.br/s/CIDADE/homes?checkin=AAAA-MM-DD&checkout=AAAA-MM-DD&adults=N`
(cidade com hífen no lugar do espaço, ex.: `Rio-de-Janeiro`) e pedir as 6
opções mais baratas com **nome, preço total, nota e link do anúncio**, copiadas
como estão na página. Preço que o agente diz ter lido só por resumo não entra.

## 4. Entregar

Curto, em tabela, na língua dele. Pra cada parte (voo, hotel, Airbnb):

- **O mais barato**, com o **site onde está mais barato** e o preço.
- **O mais prático** (voo direto ou mais curto; hotel mais bem avaliado ou
  mais bem localizado) se o preço for próximo.
- **A minha recomendação**, numa linha, com o motivo.
- Total da viagem (voo + hospedagem) da combinação recomendada.
- O link pra ver e comprar (Google Voos abre o site escolhido; hotel e Airbnb
  com o link do anúncio).

Sempre dizer **a data e hora da cotação**: preço de passagem muda no mesmo dia.

**Regras:**
- **Nunca inventar preço.** Só o que veio do script ou do Airbnb. Faltou?
  Dizer que não achou.
- **Nunca comprar, reservar nem preencher cartão.** A compra é com ele.
- Se o portal mais barato for desconhecido ou pequeno (ex.: Travomint,
  kiss&fly, Gotogate), avisar que é agência menos conhecida e mostrar também o
  melhor preço em site grande (companhia, Decolar, Booking, MaxMilhas).
- 123Milhas: está em recuperação judicial desde 2023. Se for a mais barata,
  avisar o risco.
- Bagagem: o preço básico das companhias no Brasil costuma não ter mala
  despachada. Lembrar ele disso quando a diferença entre opções for pequena.

## Modo links (sem o código, ex.: no celular)

Não há preço de voo nem de hotel. Montar os links já preenchidos e mandar,
dizendo que pra cotação completa ele pede no notebook:

- Google Voos: `https://www.google.com/travel/flights?q=Voos%20de%20ORIGEM%20para%20DESTINO%20em%20AAAA-MM-DD%20volta%20AAAA-MM-DD&hl=pt-BR&curr=BRL`
- Skyscanner: `https://www.skyscanner.com.br/transporte/passagens-aereas/ORIG/DEST/AAMMDD/AAMMDD/` (códigos em minúsculo)
- Decolar: `https://www.decolar.com/shop/flights/results/roundtrip/ORIG/DEST/AAAA-MM-DD/AAAA-MM-DD/ADULTOS/0/0`
- MaxMilhas: `https://www.maxmilhas.com.br/busca-passagens-aereas/RT/ORIG/DEST/AAAA-MM-DD/AAAA-MM-DD/ADULTOS/0/0/EC`
- Booking: `https://www.booking.com/searchresults.pt-br.html?ss=CIDADE&checkin=AAAA-MM-DD&checkout=AAAA-MM-DD&group_adults=N&order=price`
- Airbnb: o preço real continua saindo pelo `web-fetch` (ver acima).
