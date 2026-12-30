# Série semanal: frase do dia

**Uma frase por dia, todos os dias, inclusive fim de semana** (desde 18/out/2026; antes era só segunda a sexta).
Nenhuma frase repete: conferir `ja-usadas.md` antes de montar.

Irmã da série de Provérbios: mesma paleta e a mesma faixa de ouro na lateral.
A composição é invertida de propósito, pra o seguidor reconhecer qual é qual
sem ler. **Na de Provérbios ele pensa, de lado. Aqui ele aponta pra quem lê, e
a frase vem por cima.**

## Como gerar

```
node render.js
```

Precisa de `NODE_PATH` apontando pra `scripts/node_modules`.

## A foto

**Desde 3/dez/2026: a foto troca toda semana** (pedido dele). Fotos claras, de preferência sorrindo, tratadas com menos brilho (`brightness(.84) contrast(1.06) saturate(.92)`), assentadas por `assets/assentar-fotos-semanais.js` (`node assets/assentar-fotos-semanais.js foto-dez-sem2 ...`: lê `<nome>-original.jpg`, grava `<nome>.jpg`). Cada dia aponta a foto no campo `foto` do JSON do mês. Dezembro: ver a tabela em `agendados-2026-12.md`. Fonte boa: o ensaio do Bernardo Coelho em `~/Pictures/gilbertosena-photo-download-1of1/fotos/`. Não repetir foto de mês anterior.

**Janeiro de 2027: uma foto diferente por dia**, com cor própria por dia (`frases-janeiro.json`, `card-janeiro.html`, `render-janeiro.js`; fotos em `fotos-janeiro/`). Agendado em 30/dez: ver `agendados-2027-01.md`.

Histórico:

**Desde 8/nov/2026: a foto de terno azul, de braços cruzados** (pedido dele em 2/nov, também no card de 30/11).
Original em `assets/foto-novembro-original.jpg` (chegou comprimida pelo chat, 726 px; se ele mandar o arquivo
original, refazer), assentada por `assets/assentar-foto-novembro.html` em `assets/foto-novembro.jpg`. As frases de
8 a 30/11 estão em `frases-novembro.json` (com legenda e ID da Zernio) e geram com
`node render.js frases-novembro.json`; os cards prontos estão em `jpg-novembro/`.

A foto de outubro, descrita abaixo, é a de quem aponta:

`assets/foto.jpg`, já tratada: a figura foi recortada do topo da cabeça até
abaixo das mãos e assentada numa tela 4:5 com folga preta em cima, que é onde
o texto entra. **As duas mãos apontando precisam aparecer inteiras**, é o
gancho da imagem.

Pra trocar a foto, manda a original e eu refaço o assentamento. Não dá pra
simplesmente substituir o arquivo: o enquadramento é calculado.

## Os arquivos

| | |
|---|---|
| `frases.json` | as 5 frases, uma por dia útil |
| `card.html` | o desenho |
| `render.js` | gera os PNG |
| `jpg/` | os cards prontos pra postar |
