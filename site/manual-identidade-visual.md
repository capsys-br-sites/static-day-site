# Manual de Identidade Visual & Guia de Estilos — Dra. Dayane Lopes

**Especialidade:** Obesidade & Metabolismo (Obesidad y Salud Metabólica)  
**Estética:** *Quiet Luxury* — Minimalista, Sofisticada e Orgânica  
**Arquivos de Apresentação:** [`identidade-visual.html`](./identidade-visual.html) · [`index.html`](./index.html) · [`links.html`](./links.html)

---

## 1. Conceito e Direção Criativa

A identidade visual da **Dra. Dayane Lopes** traduz uma medicina contemporânea, ética, acolhedora e baseada em ciência — distante de clichês clínicos frios ou estéticas chamativas.

- **Sofisticação Silenciosa (*Quiet Luxury*):** ausência de cores saturadas ou elementos ruidosos. A autoridade é comunicada pela proporção, respiro visual, traços finos e contraste equilibrado.
- **Acolhimento Orgânico:** tons quentes e terrosos (`#F7F4EF`, `#DCCDBD`, `#A88F7B`) evocam linho, pedra natural e calma, reduzindo a ansiedade típica do ambiente médico.
- **Equilíbrio Editorial:** o contraste entre o **Carvão (`#3A3838`)** e o **Alabaster (`#F7F4EF`)** substitui o preto e branco puros, mantendo altíssima legibilidade sem dureza visual.

---

## 2. Paleta de Cores Oficial

### 2.1. Cores Principais (5 Tons Base)

| Amostra | Nome | HEX | RGB | Papel na Identidade |
| :--- | :--- | :--- | :--- | :--- |
| `■` | **Alabaster / Off-White** | `#F7F4EF` | `247, 244, 239` | Fundo principal e respiro visual |
| `■` | **Areia Suave / Bege** | `#DCCDBD` | `220, 205, 189` | Fundos secundários, faixas de destaque, molduras e divisores |
| `■` | **Taupe / Caramelo Frio** | `#A88F7B` | `168, 143, 123` | Cor de apoio, filetes, bordas ativas, detalhes decorativos |
| `■` | **Greige / Marrom Cinzento** | `#8D8076` | `141, 128, 118` | Cor principal da marca, subtítulos, ênfases itálicas e ícones |
| `■` | **Carvão / Grafite Escuro** | `#3A3838` | `58, 56, 56` | Tipografia principal, botões primários, seções de contraste e rodapé |

### 2.2. Proporção de Uso — Regra 60-30-10

- **60% Base (Fundos Claros):** `#F7F4EF` (Alabaster) e `#DCCDBD` (Areia Suave) dominam a composição para transmitir leveza e amplitude.
- **30% Estrutura (Identidade):** `#8D8076` (Greige) e `#A88F7B` (Taupe) estruturam hierarquia, ícones, molduras, bordas, destaques e blocos de marca.
- **10% Contraste (Leitura e Âncoras):** `#3A3838` (Carvão) concentra-se em títulos, textos corridos, CTAs principais e blocos escuros estratégicos (como a seção *Jornada del Paciente* e o rodapé).

### 2.3. Tons Derivados e Superfícies de Interface (CSS)

Para garantir elevação sutil entre camadas e acessibilidade WCAG AA/AAA sem sair da harmonia original, o site utiliza derivações tonais diretas da paleta:

| Variável CSS | HEX / RGBA | Função na Interface |
| :--- | :--- | :--- |
| `--color-alabaster` | `#F7F4EF` | Fundo global (`body`, hero, especialidades, FAQ) |
| `--color-alabaster-light` | `#FCFBF8` | Superfície elevada de cards sobre o fundo Alabaster |
| `--color-sand` | `#DCCDBD` | Card de contato, badges sobre escuro, detalhes |
| `--color-sand-soft` | `#EDE5DC` | Top-bar e faixa da seção de vídeo (transição suave) |
| `--color-taupe` | `#A88F7B` | Bordas de destaque, traços divisores, botão play |
| `--color-taupe-dark` | `#8C7461` | Labels pequenos em caixa alta sobre fundo claro (contraste reforçado) |
| `--color-greige` | `#8D8076` | Subtítulos da marca, ênfase itálica no H1, hover de ícones |
| `--color-greige-dark` | `#74685F` | Hover dos botões primários e links ativos |
| `--color-charcoal` | `#3A3838` | Texto principal, botões primários, fundo da seção Jornada |
| `--color-charcoal-deep` | `#2B2929` | Base profunda do rodapé e moldura do smartphone |
| `--color-text-secondary` | `#5C5550` | Parágrafos e descrições com leitura confortável |
| `--color-text-muted` | `#787069` | Legendas e metadados discretos |
| `--color-border` | `rgba(168, 143, 123, 0.28)` | Linhas finas de cards, cabeçalho e separadores |

### 2.4. Contraste e Acessibilidade

| Combinação (Texto sobre Fundo) | Contraste Aprox. | Classificação | Indicação |
| :--- | :--- | :--- | :--- |
| `#3A3838` sobre `#F7F4EF` | ~10.6 : 1 | WCAG AAA | Textos corridos, títulos e leitura longa |
| `#3A3838` sobre `#DCCDBD` | ~7.7 : 1 | WCAG AAA | Blocos em Areia Suave (ex.: Contato) |
| `#F7F4EF` sobre `#3A3838` | ~10.6 : 1 | WCAG AAA | Seções escuras, botões primários e rodapé |
| `#5C5550` sobre `#F7F4EF` | ~6.7 : 1 | WCAG AA/AAA | Parágrafos secundários e subtítulos |
| `#F7F4EF` sobre `#8D8076` | ~3.5 : 1 | WCAG AA (Grande) | Usar apenas em logos, títulos grandes ou blocos gráficos (evitar texto miúdo) |

---

## 3. Sistema Tipográfico

A composição tipográfica combina três famílias do Google Fonts que conversam diretamente com o desenho fino da logo oficial:

```html
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=Montserrat:wght@300;400;500;600;700&family=Shippori+Mincho:wght@400;500;600&display=swap" rel="stylesheet">
```

### 3.1. Papéis de Cada Fonte

1. **Cormorant Garamond** (`--font-heading`) — *Serifada Clássica Editorial*
   - **Onde usar:** Títulos principais (`h1`–`h4`), nome da marca no cabeçalho e citações de impacto.
   - **Pesos recomendados:** `400` (Regular), `500` (Medium — padrão de títulos), `600` (SemiBold em subtítulos de cards), `500 Italic` em `#8D8076` para destacar palavras-chave.
   - **Diretriz:** Evitar peso `700` pesado em títulos grandes; a beleza da Cormorant Garamond está nos traços finos e elegantes.

2. **Montserrat** (`--font-body`) — *Sem Serifa Geométrica Limpa*
   - **Onde usar:** Parágrafos, navegação, botões, etiquetas (*eyebrows*), listas, FAQ, rodapé e subtítulo da marca (`OBESIDAD & METABOLISMO`).
   - **Pesos recomendados:** `400` (corpo de texto), `500` (navegação e metadados), `600` (botões, tags e destaques inline).
   - **Diretriz:** Em rótulos pequenos em caixa alta (`uppercase`), aplicar `letter-spacing` generoso (`0.14em` a `0.22em`).

3. **Shippori Mincho** (`--font-editorial`) — *Serifada Editorial Delicada*
   - **Onde usar:** Aplicações especiais e microdetalhes de assinatura — numeração de etapas (`01`, `02`, `03`, `04`), selos de matrícula (`M.N. 000000 · AR`) e detalhes minimalistas de papelaria.
   - **Pesos recomendados:** `400` e `500`.

### 3.2. Escala Tipográfica do Site

| Elemento | Família | Desktop | Mobile (`<=768px`) | Peso | Altura de Linha | Tracking |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Hero H1** | Cormorant Garamond | `3.9rem` (62px) | `2.5rem` (40px) | `500` | `1.10` | `-0.015em` |
| **Título de Seção (H2)** | Cormorant Garamond | `2.75rem` (44px) | `2.2rem` (35px) | `500` | `1.18` | `-0.01em` |
| **Título de Card (H3)** | Cormorant Garamond | `1.48rem` (24px) | `1.48rem` (24px) | `600` | `1.20` | `0` |
| **Numeração Editorial** | Shippori Mincho | `2.05rem` (33px) | `2.05rem` (33px) | `400` | `1.00` | `0.06em` |
| **Tag / Eyebrow** | Montserrat | `0.70rem` (11px) | `0.62rem` (10px) | `600` | `1.20` | `0.20em` (UPPER) |
| **Navegação** | Montserrat | `0.74rem` (12px) | `0.78rem` (12.5px) | `500` | `1.20` | `0.08em` (UPPER) |
| **Botão (CTA)** | Montserrat | `0.82rem` (13px) | `0.82rem` (13px) | `600` | `1.00` | `0.08em` (UPPER) |
| **Texto Corrido** | Montserrat | `0.96rem` (15.5px) | `0.92rem` (14.7px) | `400` | `1.80` | `0` |

---

## 4. Arquitetura e Versões da Logo

### 4.1. Anatomia da Marca

A logo oficial é composta por três elementos harmonizados:
1. **Monograma `DL`:** traço contínuo, orgânico e minimalista com ponto superior delicado.
2. **Assinatura Principal:** `DRA. DAYANE LOPES` em serifada contemporânea de alto contraste.
3. **Subtítulo Institucional:** `OBESIDADE & METABOLISMO` em caixa alta sem serifa com amplo espaçamento entre letras.

### 4.2. Inventário de Arquivos (`site/assets/img/`)

| Pasta / Arquivo | Dimensão | Cor | Uso Recomendado |
| :--- | :--- | :--- | :--- |
| `logo/originais/logo_original.png` | `2048 × 2048` | Preto/Grafite | Arquivo-matriz de alta resolução (impressão/edição) |
| `logo/originais/logo_comprimida.png` | `800 × 800` | Preto/Grafite | Cópia original compactada |
| `logo/logo-completa.png` | `900 × 427` | Carvão `#3A3838` | Logo completa recortada para fundos claros (`#F7F4EF`, `#FFFFFF`, `#DCCDBD`) |
| `logo/logo-completa-clara.png` | `900 × 427` | Alabaster `#F7F4EF` | Logo completa recortada para fundos escuros (`#3A3838`, `#2B2929`, `#8D8076`) |
| `logo/logo-monograma.png` | `202 × 240` | Carvão `#3A3838` | Cabeçalho do site, assinaturas horizontais e selos claros |
| `logo/logo-monograma-greige.png` | `202 × 240` | Greige `#8D8076` | Marca d'água de fundo, box de contato e detalhes sutis |
| `logo/logo-monograma-claro.png` | `202 × 240` | Alabaster `#F7F4EF` | Badges escuros, avatares e sobreposições em Carvão/Greige |
| `icons/favicon-*.png` & `favicon.ico` | `16–96 px` | `#F7F4EF` em `#3A3838` | Aba do navegador (traço reforçado para nitidez em tamanho reduzido) |
| `icons/apple-touch-icon.png` & `icon-*.png` | `180–512 px` | `#F7F4EF` em `#3A3838` | Ícone de atalho mobile, PWA e Schema.org |

### 4.3. Composições e Alinhamentos Permitidos

- **Vertical / Centralizada (Principal):** uso em capas, rodapés, receituários, página de links, tela de vídeo e apresentações. Largura mínima recomendada em telas: `160px` (para manter o subtítulo legível).
- **Horizontal — Monograma à Esquerda + Texto à Direita:** composição oficial da barra de navegação do site. O monograma (`36px`–`44px` de altura) é separado do nome por um filete vertical sutil em Taupe (`1px`).
- **Horizontal — Texto à Esquerda + Monograma à Direita:** variação editorial recomendada para verso de cartões, rodapés de documentos, carimbos digitais e layouts assimétricos.
- **Somente Monograma (`DL`):** favicons, fotos de perfil, selos, marca d'água (`opacity: 0.04` a `0.08`) e aplicações abaixo de `140px` de largura.
- **Somente Tipografia:** cabeçalhos editoriais mínimos quando o monograma já estiver visível na mesma composição.

### 4.4. Área de Proteção e Usos Indevidos

- **Área de respiro:** manter margem livre mínima equivalente à altura da letra `"D"` do nome ao redor de toda a marca.
- **Não fazer:**
  - Não distorcer proporções (esticar horizontal ou verticalmente).
  - Não aplicar sombras pesadas, brilhos neon ou gradientes chamativos sobre o traço da logo.
  - Não aplicar a logo escura (`#3A3838`) diretamente sobre fundos escuros ou fotos muito escuras sem contraste.
  - Não usar a logo completa em tamanhos minúsculos (ex.: `< 120px` de largura), onde `OBESIDADE & METABOLISMO` perde legibilidade — nesses casos, usar o **Monograma `DL`**.

---

## 5. Linguagem de Interface e Estilos do Site

### 5.1. Formas, Bordas e Profundidade
- **Bordas finas (*hairlines*):** preferência por contornos sutis (`1px solid rgba(168, 143, 123, 0.28)`) no lugar de sombras pesadas.
- **Silhueta orgânica:** moldura principal em arco arquitetônico (`border-radius: 220px 220px 16px 16px`) com duplo contorno deslocado em Taupe (`#A88F7B`), e moldura assimétrica na seção *Sobre Mí* (`border-radius: 16px 140px 16px 16px`).
- **Raio padrão de componentes:** botões `6px`, cards `12px`, containers principais `20px`, tags e ícones circulares `9999px`.

### 5.2. Botões e Interações
- **Botão Primário:** fundo Carvão `#3A3838`, texto Alabaster `#F7F4EF`, caixa alta espaçada (`0.08em`). No hover, transita suavemente para Greige Escuro `#74685F` com elevação de `-2px`.
- **Botão Secundário:** fundo transparente, texto Carvão `#3A3838`, borda `rgba(141, 128, 118, 0.42)`. No hover, ganha véu suave em Areia Suave (`rgba(220, 205, 189, 0.3)`).
- **Curva de animação:** `cubic-bezier(0.16, 1, 0.3, 1)` entre `0.28s` e `0.42s` — movimento fluido, calmo e sem exageros.

### 5.3. Diretriz Fotográfica
- Retratos com fundo claro neutro/off-white (como `assets/img/fotos/dayane.jpg`), iluminação natural suave e vestimenta em tons neutros (preto, carvão, bege, off-white, linho) integram-se perfeitamente ao fundo `#F7F4EF`.

---

## 6. Estrutura Organizada de Ativos (`site/`)

```text
site/
├── index.html                    # Site institucional principal
├── style.css                     # Folha de estilos principal
├── script.js                     # Interações (menu mobile, FAQ, scroll reveal)
├── links.html                    # Página de Links (Bio)
├── links.css                     # Estilos da página de Links
├── identidade-visual.html        # Apresentação interativa da marca para envio ao cliente
├── manual-identidade-visual.md   # Este documento técnico de identidade visual
├── site.webmanifest              # Configuração PWA com nova paleta e ícones
├── favicon.ico                   # Favicon multi-resolução
└── assets/
    ├── cores/
    │   └── an_lise_da_paleta_de_cores_lune_hair_salon.md
    └── img/
        ├── fotos/
        │   └── dayane.jpg
        ├── icons/
        │   ├── apple-touch-icon.png
        │   ├── favicon-32x32.png
        │   ├── favicon-48x48.png
        │   ├── favicon-96x96.png
        │   ├── icon-192x192.png
        │   └── icon-512x512.png
        └── logo/
            ├── logo-completa.png
            ├── logo-completa-clara.png
            ├── logo-monograma.png
            ├── logo-monograma-claro.png
            ├── logo-monograma-greige.png
            └── originais/
                ├── logo_original.png
                └── logo_comprimida.png
```
