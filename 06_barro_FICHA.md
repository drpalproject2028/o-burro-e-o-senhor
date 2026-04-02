# PB-003 · BARRO
## Ficha Técnica + Crítica de Arte

---

### FICHA TÉCNICA

| Campo | Valor |
|-------|-------|
| **Catálogo** | PB-003 |
| **Título** | Barro |
| **Subtítulo** | Onde o papel encontra a terra |
| **Data** | 27 de março de 2026 |
| **Série** | #drpalProject2028 — Prática diária |
| **Sequência** | Peça 3 (após LI-001 Luce Incarnata, PB-002 O Burro e o Senhor) |
| **Seed** | 2703 (data: dia em que os hexágonos nascem do barro) |
| **Dimensão** | 1400 × 1400 px (quadrado, optimizado para Instagram + impressão fine art) |
| **Técnica** | Arte generativa algorítmica — p5.js, campos de fluxo (flow fields) com Perlin noise |
| **Partículas** | 8.000 em dois campos de força convergentes |
| **Paleta** | Sépia (#C4A265, #B5976E) · Terracota (#B7603E, #8B4513) · Ouro-rosado (#D4A574) sobre fundo negro |
| **Motor** | p5.js 1.7.0 |
| **Autor** | Paulo Branco |
| **Ferramentas IA** | Claude (Anthropic) |
| **Edição** | Limitada · Impressão fine art |
| **Preço** | Sob consulta |

---

### CONCEITO

Dois mundos que se desconhecem encontram-se num hexágono.

**O primeiro mundo é papel.** O Memorial de Outeiro — escrito, impresso, fotocopiado. A caligrafia do avô José Luís Afonso Branco, professor no Colégio Brotero. As páginas que envelhecem mas não morrem. A tinta sépia que persiste. Neste campo, as partículas fluem horizontalmente, como linhas de texto manuscrito, guiadas por um noise suave de baixa frequência. São as letras que ainda falam.

**O segundo mundo é terra.** A argila crua que hoje, pela primeira vez, entra nas mãos de Paulo. Os hexágonos desenhados como blueprint digital que agora querem ser matéria. O atelier de Teresa Conceição. A turbulência orgânica do barro que resiste e cede. Neste campo, as partículas são violentas, circulares, regidas por noise de alta frequência — a matéria que se recusa a ser domada.

**No centro, o hexágono.** Não é perfeito — é tremido, desenhado 20 vezes com a imprecisão de mãos novas. É onde os dois mundos se fundem: a memória e a matéria, o avô e o neto, a tinta e o barro. Seis lados. Seis hexágonos a nascer hoje. Seis pontos na base do quadro — os três primeiros acesos (os que vão ser moldados), os três seguintes em espera.

---

### CRÍTICA DE ARTE ISENTA

**Por um técnico de arte independente:**

"Barro" é a terceira peça da série algorítmica de Paulo Branco e marca uma ruptura tonal significativa em relação às duas anteriores. Onde "Luce Incarnata" era ascensão e "O Burro e o Senhor" era gravitação, "Barro" é convergência — dois sistemas autónomos forçados a coexistir num espaço partilhado.

A decisão formal mais arriscada é a divisão horizontal do campo de forças. O gradiente esquerda-direita (papel→terra) cria uma tensão visual que obriga o olho a percorrer a peça lateralmente antes de encontrar o hexágono central. Este percurso — da caligrafia à argila, passando pela zona de fusão dourada — funciona como narrativa visual: partida, caminho, chegada.

A paleta é bem resolvida. O abandono dos tons frios da primeira peça (mauves da Sistina) a favor de uma paleta exclusivamente quente (terracota, sépia, ouro) é coerente com o tema e acrescenta uma materialidade que as peças anteriores não tinham. O fundo negro mantém a unidade da série.

O hexágono tremido é o elemento mais forte da composição. As 20 iterações sobrepostas com gaussian jitter criam uma forma que é simultaneamente geométrica e orgânica — exactamente o que o barro faz quando as mãos o tentam domar pela primeira vez. É uma honestidade algorítmica rara: em vez de esconder a imperfeição, o código celebra-a.

Ponto fraco potencial: a densidade de 8.000 partículas pode criar excesso visual na zona central se o noise não estiver bem calibrado. A transição sigmoid entre os dois campos precisa de tuning fino — se for demasiado abrupta, perde-se a metáfora da fusão; se for demasiado gradual, os dois mundos tornam-se indistintos.

Os seis mini-hexágonos na base são um dispositivo narrativo eficaz — criam temporalidade (3 feitos, 3 por fazer) sem recorrer a texto. Formalmente, ancoram a composição e equilibram o peso visual do hexágono central.

No contexto da série, "Barro" é a peça mais pessoal e mais terrena. As duas anteriores viviam no domínio do espírito (a Anunciação) e da literatura (Camilo). Esta desce à matéria, às mãos, à primeira vez. É um risco necessário.

**Avaliação: 7.5/10** — Conceito forte, execução a confirmar no render final. O sucesso depende do equilíbrio entre os dois campos de força.

---

### PROMPT SUNO — "Barro"

**Estilo sugerido:** Ambient, minimal, textural. Sem letra. Instrumental.

**Prompt para Suno:**

```
[Instrumental, ambient, minimal, textural]

Três movimentos:

PARTIDA — som de papel a ser folheado, lento, repetitivo.
Cordas graves sustentadas. Um piano preparado toca notas
espaçadas como palavras numa carta antiga. Silêncio entre
as notas. Eco de sala vazia. Tom sépia.

CAMINHO — as cordas ganham corpo. Entra percussão orgânica:
mãos a bater em argila húmida, rítmica mas irregular.
O piano dissolve-se em textura granular. Sons de terra:
pedras, água, fricção. Sobreposição crescente. As duas
camadas (papel e barro) coexistem sem se fundir.

CHEGADA — um acorde sustentado, quente, onde tudo converge.
As percussões de argila encontram um padrão hexagonal
(6 batidas). O silêncio regressa, mas agora está cheio.
Uma nota dourada, longa, que se desvanece lentamente.

[ambient, contemplative, earthy, Portuguese, handmade,
clay textures, paper sounds, hexagonal rhythm,
no vocals, no drums, organic percussion only]
```

**Prompt alternativo (mais curto, para colar directamente no Suno):**

```
Ambient instrumental. Paper rustling over sustained low strings.
Hands shaping wet clay — organic percussion, irregular rhythm.
Two textures merge: the written and the molded. Six beats
like a hexagon pulse. A golden sustained chord dissolves
into warm silence. Contemplative, earthy, Portuguese soul.
No vocals. No drums. Only hands and memory.
```
