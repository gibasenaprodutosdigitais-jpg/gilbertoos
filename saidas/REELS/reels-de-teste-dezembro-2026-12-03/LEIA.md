# Reels de teste de dezembro: 60 reels, 6 por dia, de 4 a 13/12

Pedido dele em 3/dez/2026: "lembra os reels que refizemos, gostaria de postar 6 destes, inclusive os das músicas,
no reels de teste" e "são 6 por dia pelos próximos 10 dias a princípio".

- **Só Instagram**, como **reel de teste** (trial reel): primeiro aparece pra quem não segue o perfil. Com
  `SS_PERFORMANCE`, o próprio Instagram passa o reel pros seguidores se ele for bem. Na Zernio cada post volta com
  `isTrialReel: true`.
- **Horários (Brasília):** 7h, 10h, 14h, 16h, 20h e 22h.
- **Mistura:** de 4 a 11/12, 4 falas dele + 2 de música por dia; em 12 e 13/12, 5 falas + 1 música.
  São 42 falas e 18 músicas.
- Agendados e conferidos em 3/dez: **60 de 60**, sem horário repetido. IDs no `plano.json`.
- **9/dez, pedido dele ("podemos soltar as de sinfonias no reels normal"):** as 8 músicas que ainda estavam na fila
  (m06, m18, m07, m08, m09, m10, m11, m12) saíram do teste e vão como **reel normal**, no mesmo dia e hora. As falas
  seguem como teste. Motivo: até 8/12 a música teve de 128 a 1.405 views com quem não segue, e as falas, de 19 a 69.
  As 10 músicas que já saíram como teste ficam como estão.

## As falas (42)

São os **cortes reestruturados nº 1** (`../cortes-reestruturados-numero-1/`), com o vídeo e o texto de lá. O plano
aponta direto pros arquivos daquela pasta: não mover nem apagar até 13/12.

Ficaram de fora: os 8 marcados `segurar` (31, 41, 42, 54, 66, 85, 87, 91), os 77, 78 e 68, os da AME (já
rodaram como teste em novembro) e os que dependem de data ou prazo da reforma (27, 46, 81, 82, 83, 84, 86, 90),
pela regra "nada com data depois da data".

Uma correção: a legenda do r1-12 tinha "teu" e saiu com "você". Na versão que já foi pro YouTube e pro TikTok, o
"teu" continua.

## As músicas (18)

Os vídeos de música clássica que já tinham saído em outubro, **refeitos**, com os originais vindos do Downloads dele
(pastas `prontos-react`, `cinco-novos` e `seis-download-com @ -001`):

- capa de 1,4 s com headline nova cobrindo o rosto (regra dele de 12/nov);
- enquadramento 4% mais fechado e cor pelo clima da obra;
- áudio normalizado, velocidade normal (música acelerada soa errada) e arquivo novo por dentro;
- legenda nova em cada um, com fatos da obra e pergunta no fim. Textos em `musica.json`.

## Arquivos

- `plano.json`: os 60 posts, com dia, hora, legenda, URL e ID da Zernio.
- `musica.json`: as 18 músicas (origem, headline, legenda, paleta, duração).
- `videos/` (só as 18 músicas) e `capas/`: os vídeos ficam fora do GitHub.
- `ferramenta/refazer_musica.py`: refaz os vídeos de música (usa o motor dos cortes reestruturados).
- `ferramenta/subir.py`: sobe um bloco de vídeos pra Zernio e grava a URL no plano.
- `ferramenta/marcar.py`: grava o ID de cada post agendado no plano.

## Depois de 13/12

Ver na Zernio quais reels o Instagram passou pros seguidores. Isso mostra que tipo de conteúdo pega com quem ainda
não segue. Se ele quiser continuar, os próximos saem da mesma forma.
