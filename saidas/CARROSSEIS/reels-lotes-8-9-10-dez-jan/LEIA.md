# Carrosséis das 18h, de 19/dez/2026 a 22/jan/2027

Cada carrossel sai do reel do mesmo dia (lotes 8, 9 e 10, ver `saidas/REELS/reels-lotes-8-9-10-2026-12-18/LEIA.md`).
O reel conta a história e o carrossel orienta o que fazer.

Vão às 18h, horário de Brasília, no Instagram e na página "Gilberto Sena" do Facebook.

## O que tem aqui

- `textos.md`: o texto de todos os carrosséis, dia a dia, e o que ficou de fora (e por quê).
- Uma pasta por dia (`NN-DD-MM-assunto/`), cada uma com:
  - `carrossel.html`;
  - as imagens em `instagram/`;
  - a `legenda.md`.
- `gerar.py`: monta o HTML e a legenda a partir do `textos.md`.
- `render.js`: transforma o HTML em imagem. Roda com
  `NODE_PATH=<repo>/scripts/node_modules node render.js <pasta>`.

Se mudar um texto, mude primeiro no `textos.md`. Depois rode o `gerar.py` e o `render.js` só da pasta daquele dia.
