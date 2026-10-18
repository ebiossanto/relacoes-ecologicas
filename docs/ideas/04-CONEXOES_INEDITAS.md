# 04 — Conexões Inéditas (CX-1…CX-10)

Extensão dos cruzamentos C1–C8 de `docs/research/06-CRUZAMENTOS.md`. Cada conexão segue o
formato do briefing: *que papers sugerem / que já propuseram (não duplicar) / que descartam /
ponte específica / apoios à viabilidade-refutação-implementação*. IDs conforme `07-FONTES.md`.

---

## CX-1 — Replicador × lumpability: quando a dinâmica de frequências é preservada pela agregação

| Campo | Conteúdo |
|-------|----------|
| Que papers sugerem | [P02 Q17]: a Markovização (k = f/x) converte o sistema no modelo de replicador η_i (E-5.4). [P01 E-8.1–E-8.4]: lumping exato preserva os autovalores. [N14,N25] Iwasa: a formalização de Gatto é a base do módulo unificado. |
| Que já propuseram | Ninguém propôs a **condição de lumpability do replicador**: para quais particionamentos {S} o sistema η de 10 estados se reduz a um replicador em 3 estados sem perda de informação? P02 Q17 é sobre barreira de escalas; a conexão com a condição formal de Kemeny–Snell (P01 E-8.2) é nova. |
| Que descartam | [P04]: as agregações do P04 são sempre exatas — logo, para esses casos, a condição é satisfeita trivialmente. A questão só é não-trivial para agregações aproximadas (E-8.3). |
| Ponte específica | Lump(A, grupos) aplicado ao gerador do replicador; ΔHid (E-8.1) como custo de violar a condição. |
| Apoios viabilidade | [P01 E-8.2, E-8.4] (teorema, verificado). Apoios refutação: [P01 E-8.3] (lumping aproximado é permitido, mas ΔHid pode ser grande). Apoios implementação: [N01,N26] (enaR lê matrizes de fluxo prontas). |
| Status | Teorema proposto: a condição de lumpability do replicador é (i)–(iii) de P01 E-8.2 aplicadas a η. |
| Experimento | E4 estendido: aplicar ΔHid ao sistema η de 10 estados agregando por η-alvos (P01 E-5.5: η₁ > 2,683 η₂ > 3,25 η₃). |

## CX-2 — Ascendência × transformidade endógena: A/T como leitura do regime termodinâmico

| Campo | Conteúdo |
|-------|----------|
| Que papers sugerem | [P02 Q9] (τ endógena + teorema da potência máxima), [P02 Q16] (ascendência A vs fluxo de energia), [P01 E-10.3–E-10.5]. |
| Que já propuseram | [M09] Ulanowicz quantificou a ascendência; [M35,M49] conectaram-na à teoria de informação; mas **ninguém** testou se A e τ (endógena) co-variam como prevê a otimização de produção. |
| Que descartam | [M09]: a ascendência pode cair por aumento de diversidade sem colapso — A baixa ≠ τ baixa necessariamente. |
| Ponte específica | Se τ* é o ponto-fixo de P02 Q9, então em regime saturado (E-2.3) a produção cai e A ≈ H·Φ (entropia × fluxo) deveria cair com ela. Conjectura: A/(τ*·Φ) é invariante ao longo do caminho de otimização. |
| Apoios viabilidade | [P01 E-10.1, E-10.5] (ascendência e potência máxima implementadas). Refutação: [M09] (A pode cair independentemente). Implementação: [N01] (enaR calcula A). |
| Status | Conjectura [N] — exige teste numérico. |
| Experimento | E2+E3 combinados: ao longo do caminho de otimização, medir A, τ* e Φ e testar a invariância. |

## CX-3 — Q13 (não-comutatividade) × invariante de transformidade: a ordem coarse→detail importa?

| Campo | Conteúdo |
|-------|----------|
| Que papers sugerem | [P02 Q13] (Q13 é a #1 em originalidade segundo 08-SINTESE §3.1), [P01 E-8.2–E-8.4], [P04] (autovalores ramificados). |
| Que já propuseram | Ninguém. Os trabalhos de não-comutatividade (T22,T23) são sobre ordem de operadores termodinâmicos; a aplicação a transformidade efetiva em redes é nova. |
| Que descartam | [P04]: o caso exato–exato comuta (d = 0) — logo a não-comutatividade não é propriedade da agregação em si, mas do passo aproximado. |
| Ponte específica | Se coarse→detail→aggregate ≠ fine→coarse, a **transformidade efetiva do agregado** depende da ordem dos coarse-grainings. P01 E-2.3–E-2.6 medem transformidade por caminho; a pergunta é se ela é invariante. |
| Apoios viabilidade | [P04] (ramos verificados com precisão 1e−6). Refutação: o próprio P04 mostra que o caso exato comuta — se toda agregação relevante for exata, a não-comutatividade é um artefato de implementação. Implementação: stdlib (cmath para autovalores complexos). |
| Status | Pergunta aberta [P02 Q13] → resposta: depende da exatidão. |
| Experimento | E5 (controle exato–exato obrigatório). |

## CX-4 — Fisher × termodinâmica estocástica: I_F como marcador de pré-colapso na rede empírica

| Campo | Conteúdo |
|-------|----------|
| Que papers sugerem | [T21,T22,T23] (informação de Fisher e produção de entropia), [P01 E-9.3, E-9.6], [P02 Q15] (FI no contexto de colapso). |
| Que já propuseram | [M36] conectou informação de Fisher a não-equilíbrio em modelos bioquímicos; **ninguém** aplicou I_F a redes alimentares empíricas (EN16). |
| Que descartam | [P02 Q15]: a informação de Fisher só é informativa sobre a transição se houver um parâmetro de controle bem definido — em redes empíricas, não há. |
| Ponte específica | S (E-9.6) usa Var(J); I_F (E-9.3) usa a curvatura do log-verossimilhança. Em malhas saturadas, ambos deveriam cair juntos (regime de baixa dissipação). |
| Apoios viabilidade | [P01 E-9.3–E-9.6]. Refutação: [P02 Q15] (sem parâmetro de controle, I_F é só uma estatística). Implementação: math + EN16. |
| Status | Conjectura [N]. |
| Experimento | E2 estendido: calcular I_F junto com S e correlacionar. |

## CX-5 — Autopoiese × lumpability: o módulo autopoietico como agregação fisiologicamente fechada

| Campo | Conteúdo |
|-------|----------|
| Que papers sugerem | [P01 E-11.4–E-11.12] (módulo autopoietico), [M41,M42] (autopoiese operacional), [P01 E-8.1–E-8.4] (lumping). |
| Que já propuseram | [M41] Maturana/Varela propuseram a autopoiese; [P01 E-11.6–E-11.9] formalizaram-na com ENA. A ligação com a **condição de lumpability** (o módulo é um lumping exato do sistema?) é nova. |
| Que descartam | [P01 E-11.5] (o conceito é polissêmico) — a formalização operacional é a única utilizável. |
| Ponte específica | Se o módulo M de P01 E-11.4 for um lumping exato do sistema completo, então (i)–(iii) de E-8.2 valem e a dinámica interna de M é independente do ambiente (autonomia operacional = ΔHid = 0). |
| Apoios viabilidade | [P01 E-11.9–E-11.12] (módulo com 7 parâmetros, viável). Refutação: módulos reais raramente são exatos (E-8.3). Implementação: stdlib. |
| Status | Teorema proposto. |
| Experimento | E4 estendido: testar ΔHid = 0 para o módulo de P01 E-11.12. |

## CX-6 — MPP × hierarquia de controle de Odum: os intakes como fluxos de controle

| Campo | Conteúdo |
|-------|----------|
| Que papers sugerem | [P01 E-2.2] (intakes por espécie), [M43,M46] (Energese/H. T. Odum, hierarquia de controle), [P01 E-5.5] (η_i). |
| Que já propuseram | [M43] propôs a hierarquia de controle; [M46] a linguagem de sistemas. A **conexão formal** intakes ↔ η_i (intakes são os fluxos de controle que estratificam a rede) não foi feita. |
| Que descartam | [M46]: a linguagem de sistemas é descritiva, não tem equações fechadas — a formalização deve vir do MPP (E-5.5), não da Energese. |
| Ponte específica | P01 E-5.5 estratifica em 3 níveis; a estratificação coincide com os intakes do P02 Gargalo Plan B? Conjectura: η_i ∝ intakes_i^β com β ∈ (0,1) (saturação — HF2). |
| Apoios viabilidade | [P01 E-5.5, P02]. Refutação: [M46] (descritivismo). Implementação: stdlib. |
| Status | Conjectura [N]. |
| Experimento | E1 estendido: testar η_i vs intakes em malha empírica. |

## CX-7 — Saturação de P_use × teorema da potência máxima: violação ou otimização?

| Campo | Conteúdo |
|-------|----------|
| Que papers sugerem | [P02 Q9] (PMP), [P01 E-2.3] (balanço de potência), [T21,T22,T23] (PMP estocástico), [otra.md §7] (H4). |
| Que já propuseram | [T22,T23] provaram o PMP estocástico para processos markovianos; [M39] conectou transformidade a produção. A aplicação do PMP à **saturação de potência** (HF2) é nova. |
| Que descartam | [M39]: o PMP pode não valer em sistemas abertos com manutenção — P01 E-2.3 mostra que a manutenção consome produção. |
| Ponte específica | Se P_sat(x) = P_use·x/(K+x), então a saturação é um custo entropico (k de P01 E-9.4). Conjectura: no regime saturado, a produção atinge o PMP local. |
| Apoios viabilidade | [P01 E-9.4–E-9.6] (efeito do acoplamento na saturação). Refutação: [M39]. Implementação: stdlib. |
| Status | Conjetura [N]. |
| Experimento | E1 estendido: testar se P_sat é máxima em x = K. |

## CX-8 — Ascendência × informação de Fisher: A e I_F como medidas duais

| Campo | Conteúdo |
|-------|----------|
| Que papers sugerem | [P01 E-10.1–E-10.3], [T21,T22,T23] (FI), [M35,M49] (A ↔ informação). |
| Que já propuseram | [M35] conectou ascendência a termodinâmica; [M49] a teoria de informação. A **dualidade A–I_F** (A mede a organização; I_F mede a sensibilidade) não foi proposta. |
| Que descartam | [M09]: A e I_F podem cair independentemente (A por diversidade, I_F por ruído). |
| Ponte específica | Conjectura: A ∝ I_F·Φ em regime de otimização (P01 E-10.4). |
| Apoios viabilidade | [P01 E-10.1, E-9.3]. Refutação: [M09]. Implementação: stdlib. |
| Status | Conjetura [N]. |
| Experimento | E2 estendido. |

## CX-9 — Lumpability × autopoiese: duas noções de fechamento

| Campo | Conteúdo |
|-------|----------|
| Que papers sugerem | [P01 E-8.1–E-8.4] (lumping), [P01 E-11.4–E-11.12] (autopoiese). |
| Que já propuseram | Ninguém comparou formalmente as duas noções de fechamento (lumping exato = fechamento estocástico; autopoiese = fechamento fisiológico). |
| Que descartam | [P01 E-11.5] (autopoiese é polissêmica) — a comparação só faz sentido para a formalização operacional (E-11.6–E-11.9). |
| Ponte específica | ΔHid = 0 (lumping exato) ⇒ autonomia operacional (autopoiese)? Conjectura: sim, se o módulo for o lumping exato. |
| Apoios viabilidade | [P01 E-11.9–E-11.12]. Refutação: [P01 E-11.5]. Implementação: stdlib. |
| Status | Teorema proposto. |
| Experimento | E4 estendido. |

## CX-10 — HF2 (saturação) × balanço de calor de P01: a constante k é um custo entropico

| Campo | Conteúdo |
|-------|----------|
| Que papers sugerem | [P01 E-1.6] (balanço de calor), [P01 E-9.4] (constante k), [P02 Q13]. |
| Que já propuseram | [P01 E-1.6] formalizou o balanço de calor; [P01 E-9.4] derivou k = 2·10⁻⁷. A identificação k = custo entropico (T22,T23) é nova. |
| Que descartam | [P01 E-9.5]: k tem unidade m⁴·kg⁻²·s⁻¹ — não é uma constante de Boltzmann trivial. |
| Ponte específica | Conjectura: k ∝ k_B·T_eff com T_eff efetivo da rede. |
| Apoios viabilidade | [P01 E-9.4–E-9.6]. Refutação: [P01 E-9.5]. Implementação: stdlib. |
| Status | Conjetura [N]. |
| Experimento | E2 estendido: estimar T_eff de EN16 e comparar com k. |
