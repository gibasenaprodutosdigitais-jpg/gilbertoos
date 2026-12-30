# Reels dos lotes 8, 9 e 10 (18/dez/2026)

36 cortes que ele baixou em três lotes ("Cortes Editados - 8º, 9º e 10º lote"), quase todos do episódio #34 do
Cast de Coragem, com a Lili. Os brutos estão em `entrada-videos/cortes-editados-lotes-8-9-10/`.

## A programação (pedido dele em 18/12)

- **1 reel por dia, de 19/12 a 22/01**, alternando os lotes 8, 9 e 10.
- **No mesmo dia, 1 carrossel feito a partir do reel** (`saidas/CARROSSEIS/reels-lotes-8-9-10-dez-jan/`).
- Horários de Brasília:
  - Instagram e Facebook: reel às 12h, carrossel às 18h. No Facebook vai só a página "Gilberto Sena".
  - YouTube às 13h.
  - TikTok às 14h.
- Redes que ficam de fora:
  - Os reels de Marvel e fé no cinema não vão pro YouTube: 63, 64, 66, 67 e 70.
  - O X está fora porque não tem saldo.
  - O LinkedIn ficou fora no começo; em 30/dez entraram 20 deles, 1 por dia útil às 8h de 4 a 29/01 (`linkedin-janeiro.md`).
- **O 77 está segurado.** Ele conta a história de um cliente que morreu, e já tem bip no nome, nos lugares e nas falas
  sobre a morte, além de borrão na legenda. Só entra na fila com a palavra dele. Os ajustes estão em `g77-ajustes.json`.
- `plano-agendamento.json` guarda o que já foi agendado em cada dia e o número de cada post na Zernio.

## O que tem aqui

- `videos/`: os reels prontos (velocidade 1,22x, sem silêncio, legenda e efeitos). Eles não sobem pro GitHub.
- `capas/`: a capa de cada reel. É a capa viral que ele aprovou: etiqueta vermelha, frase grande com tarja colorida e
  "Gilberto Sena" embaixo.
- `copys.json`: a capa, a legenda, o título do YouTube e a duração de cada reel.
- `capas-ajustadas.json`: as capas que foram refeitas depois de ele ver a primeira versão.
- `ferramenta/`:
  - `montar_reels.py` monta todos os reels.
  - `capa_viral.py` faz as capas.
  - `refazer.py` refaz um reel com outra frase de capa.

## Regras das capas

- **Nenhuma linha passa da tela.** Foi o problema da capa 75, que estava "comendo letras".
- Se a letra ficar pequena, a frase é quebrada em linhas curtas, sempre com as palavras dele.
- Antes de agendar, as capas são conferidas numa grade.
