# Programa Mestre — Ecologia Teórica e Desenvolvimento de Sistemas Ecológicos

> **Documento P00** · versão 1.0 · 18/10/2026
> **Objetivo do programa:** construir uma teoria matemática de **sistemas ecológicos como redes adaptativas energéticas** — em que a estrutura da rede é parte do estado do sistema — capaz de prever, sob condições explícitas, quando a auto-organização aumenta uma potência útil definida sem destruir viabilidade, diversidade e resiliência.

---

## 1. Onde o programa está

### 1.1 Núcleo duro (já demonstrado e verificado)

O corpus contém **três teoremas com demonstração** e verificação numérica concordante. Este é o capital do programa e nada abaixo disso deve ser refeito:

| Resultado | Status | Verificação |
|---|---|---|
| **Teorema 1** — acoplamento ótimo em regime linear: $\eta_{MP}=\frac{q^2/4}{1-q^2/2}\to\frac12$ | **[T]** | `02_verificacao_numerica.py`, `P03` (B4) |
| **Proposição 2** — $X_2^*=\tfrac12 X_2^\sigma$: **não há contradição entre Odum e Prigogine** | **[T]** | `P03` (B4), razão = 0,499998 |
| **Teorema 3** — decomposição da ação $I[x]=\mathcal A[x]-\tfrac12W[x]$, com o corolário que **delimita** quando "mínima ação" = "máxima produção de entropia" | **[T]** | `02`, `P03` (B5), erro < 1e-15 |
| **Teorema 4** — quase-potencial como Lyapunov generalizado | **[T]** | identidade $\dot V=-\nabla V^{\!\top}D\nabla V\le0$ |
| **Teorema 5** — Fisher–Odum: $\dot{\bar P}=\gamma\,\mathrm{Var}_p(P)\ge0$ | **[T]** | `02`, `P03` (B6), teste integral |
| **Exemplo central** — cadeia de 2 níveis: o projeto de máxima potência estabiliza a presa em $K/2$ | **[T]** | `02`, `P03` (B5), $\alpha^*=1{,}3333$, $x_1^*=1{,}0=K/2$ |
| **Derivação de H4** — o replicador emerge de balanços, não precisa ser postulado | **[T]** | `otra.md` §7 |

### 1.2 O que falta (as lacunas reais)

| Lacuna | Onde está declarada | Linha que a ataca |
|---|---|---|
| $P_{use}$ **não está definida operacionalmente** — o protótipo usa $\Pi_{total}$ sem balanço completo | `otra.md` §3.1 | **L2** |
| O termo adaptativo do protótipo **não é o gradiente declarado** | `otra.md` §3.2 | **L1** |
| Faltam restrições físicas (coeficientes negativos, transferência > energia disponível, criação de biomassa) | `otra.md` §3.3 | **L1** |
| A interpretação termodinâmica da ação exige hipóteses adicionais (paridade temporal, relação de Einstein, balanço detalhado) | `otra.md` §3.4 | **L1** |
| O quase-potencial pode não ser suave globalmente | `otra.md` §3.5 | **L1** |
| $\rho_{ss}\propto e^{P_u/\mu}$ só vale sob mutação isotrópica e drift gradiente | `otra.md` §3.6 | **L1** |
| Transformidade ainda não é endógena (laço $\tau\to B(\tau)\to W\to C\to B$ aberto) | `Acoplamento não-linear...` §6 | **L3** |
| Não existe teoria de mudança de escala com balanços preservados e perda de informação quantificada | `organistica fisiologica/` | **L4** |
| Nenhuma calibração com dados empíricos | — | **L5** |

### 1.3 As três ideias originais em disputa — e como se unificam

O corpus produz **três formulações** que atacam o mesmo problema. Não devem ser publicadas separadamente:

| Formulação | Mecanismo | Arquivo | Se torna |
|---|---|---|---|
| **OTRA** | $da_{ij}/dt=\kappa\,\partial\Pi/\partial a_{ij}-\lambda a_{ij}$ (heurístico) | `Otea.eml` | versão corrigida = **OTRA-V** (L1) |
| **Transformidade endógena** | $b_{ji}=b^0_{ji}\exp(\sum K\theta)\exp(-\gamma\Delta C)$ (topologia fixa, coeficientes endógenos) | `Acoplamento não-linear...` | **L3** |
| **ORE-F** | $\mathcal R_{C,\rho,\Delta t}(L,\mu)=(C,L_{eff},\eta_{mem},\mathcal B,\mathcal D)$ (agregação controlada) | `organistica fisiologica/` | **L4** |

**Síntese alvo:** L1 evolui a topologia por seleção; L3 faz os coeficientes dependerem do estado; L4 garante que a agregação não destrua balanços nem esconda irreversibilidade. Um operador que reduza a todos três é o produto final do programa.

---

## 2. Inventário do corpus

### 2.1 Documentos de trabalho (núcleo MPP / OTRA)

| Arquivo | Conteúdo | Estado |
|---|---|---|
| `00_LEIA-ME_roteiro.md` | Índice do pacote MPP; 5 próximos passos | **Superado** por P00/P02 |
| `01_formulacao_variacional_MPP.md` | E1/E2/E3: teoremas 1,3,4,5, exemplo, limites | **Sólido** — não reescrever |
| `02_verificacao_numerica.py` | Verifica T1, P2, T3, Lyapunov Volterra, replicador | **Sólido** — requer numpy/scipy |
| `03_saida_verificacao.txt` | Saída do anterior | Referência |
| `Acoplamento não-linear com transformidade endógena...md` | Tensor $K$, Proposições 1–6, plano de validação | **Proposta fechada** — falta executar |
| `Otea.eml` | Protótipo OTRA original (2026-10-16) | **Histórico** — contém o termo adaptativo não-gradiente |
| `otra.md` | Crítica + OTRA-V + ruído + Pareto + teorema-alvo | **O documento mais denso do corpus** |

### 2.2 Compêndios de livros (8 arquivos "Formalizações matemáticas em ...")

Base de referência sólida. Cobrem: Jørgensen *Introduction to Systems Ecology*; Nielsen et al. *A New Ecology*; Mitsch & Jørgensen *Ecological Engineering*; Jørgensen & Bendoricchio *Fundamentals of Ecological Modelling*; Ulanowicz *Growth and Development*; Odum *Systems Ecology: An Introduction*; Jørgensen *Thermodynamics and Ecological Modelling*; Jørgensen & Svirezhev *Towards a Thermodynamic Theory for Ecological Systems*.

**Contribuição principal:** painel de índices de rede (throughflow, $N=(I-G)^{-1}$, ascendância, $\Phi$, Finn), eco-exergia e $\beta_i$, e o bloco de engenharia (Monod, Streeter–Phelps, Darcy, Manning, Stokes).

**Advertência herdada desses arquivos:** a Quarta Lei ecológica ($\max Ex_{eco}$ sob restrições) é **tentativa**, não lei física consensual; e as tabelas de $\beta_i$ variam entre publicações — conferir na fonte primária.

### 2.3 Linha paralela — sistemas dinâmicos e lógica

| Arquivo | Conteúdo | Situação |
|---|---|---|
| `questoes de logica sistemas.md` | Plano de 12 meses (Eixo A: aritmética limitada; Eixo B: complexidade de provas) | **Mantido como L6**, secundário |
| `Análise Crítica do Estudo IA-Research-Indecidibilidade-Caos + moore.md` | E1–E5: H1 refutada, E5 confirmada (7/7) | Base para a **exclusão** da sublinha de indecidibilidade |
| `expansao_experimento_e5_moore.pdf`, `questoes_sistemas_dinamicos_logica.pdf` | Fontes PDF | Não lidos (binários) |

### 2.4 Projeto recuperado de `organistica fisiologica.zip`

**Existe uma pasta `organistica fisiologica/` criada nesta rodada** — o conteúdo do zip estava inacessível para consulta. Contém o dossiê completo do ORE-F (`00`–`06` + `prototipo_operador.py`, sem dependências). É a base da linha L4.

### 2.5 Redundâncias

| Arquivo | Situação | Recomendação |
|---|---|---|
| `mpp_odum.zip` | Cópia exata de `00`–`03` | Manter como backup ou remover |
| `mpp_odum (1).zip` | Cópia exata do anterior | **Remover** (duplicata de duplicata) |

---

## 3. O que foi produzido nesta rodada

| Documento | Função |
|---|---|
| **`P00_PROGRAMA-MESTRE.md`** | Este documento: análise, inventário, organização |
| **`P01_COMPENDIO_EQUACOES.md`** | 13 blocos, ~110 equações com componentes, contexto e exemplo |
| **`P02_LINHAS_E_QUESTOES_DE_PESQUISA.md`** | 18 questões ordenadas (Q1–Q18), 6 linhas (L1–L6), 27 marcos com critério de aceitação |
| **`P03_verificacao_compendio.py`** | Verificação numérica de **todos** os exemplos do compêndio. Python puro, **sem dependências** |
| **`P04_saida_verificacao_compendio.txt`** | Saída: **30 verificações, zero falhas** |
| **`organistica fisiologica/`** | Dossiê ORE-F extraído do zip |

### 3.1 O que foi acrescentado ao trabalho (não estava no corpus)

1. **Derivação explícita de H4** registrada como teorema em P01 (E-6.2), com a condição de **falha** do MPP ($\eta_iP_i/c_i<\eta_jP_j/c_j$) — que era o passo 1 dos "próximos passos" do `00_LEIA-ME_roteiro.md`, e já estava esboçado no `otra.md` mas fora do circuito formal.
2. **18 exemplos numéricos trabalhados** com valores concretos e verificação independente, incluindo 6 que não existiam no corpus: exergia solar de corpo negro ($\psi=0{,}932389$), balanço radiativo planetário ($T_e=254{,}578$ K), eco-exergia de lago ($Ex_{sp}=5{,}730659$), ascendência de rede ($A/C=0{,}611407$), ciclagem de Finn (FCI = 0 em cadeia, $0{,}230769$ em ciclo), transformidade de 2 níveis ($\tau_2/\tau_1=10$).
3. **Unificação das três formulações** (OTRA, transformidade endógena, ORE-F) em um só programa — antes eram três projetos paralelos sem interface declarada.
4. **Critérios de aceitação quantitativos para cada um dos 27 marcos** — antes havia prazos sem definição de "pronto".
5. **Delimitação explícita das questões excluídas** (indecidibilidade; MPP universal; MEP universal; separação direta de teorias).
6. **Apêndice de erros de categoria** (P01, Apêndice B) — as 8 confusões conceituais que invalidam resultados neste campo.

---

## 4. Glossário de siglas

| Sigla | Significado |
|---|---|
| **MPP** | Princípio da Máxima Potência (Odum) |
| **OTRA** | Operador Termodinâmico de Redes Adaptativas |
| **OTRA-V** | OTRA com restrições (dinâmica projetada) |
| **ORE-F** | Operador de Renormalização Ecológica com Fechamento e Fluxos |
| **TST** | Throughflow total da rede |
| **FCI** | Finn Cycling Index (índice de ciclagem de Finn) |
| **A, C, Φ** | Ascendência, capacidade, capacidade de desenvolvimento ($\Phi=C-A$) |
| **Ex, Ex_eco, Ex_sp** | Exergia, eco-exergia, exergia específica |
| **τ, K, 𝒟** | Transformidade; tensor de acoplamento; matriz de realimentação de transformidade |
| **P_use, P_cap, D, P_maint, P_adapt** | Potência útil, capturada, dissipada; manutenção; custo de adaptação |
| **ρ*, σc, ℘_σ** | Peso ótimo de resiliência; limiar crítico; fronteira de Pareto |
| **SDM** | Modelo dinamicamente estrutural (parâmetros também evoluem) |
| **NEA** | Network Environ Analysis |
| **ELT** | Lei Ecológica da Termodinâmica (Jørgensen) — hipótese |
| **H4** | Hipótese de reinvestimento (taxa de crescimento ∝ potência útil reinvestida) |
| **H5** | Hipótese de separação de escalas ($\theta$ varia mais devagar que $x$) |

---

## 5. Como navegar

**Quero entender o estado da arte do programa** → `P00` §1
**Quero uma equação com símbolos, unidades e exemplo numérico** → `P01` (índice em §0.3)
**Quero saber o que pesquisar esta semana** → `P02` §3, linha L2, marcos L2-M1 e L2-M2
**Quero verificar que os números batem** → `python P03_verificacao_compendio.py`
(para regenerar o arquivo de saída: `python P03_verificacao_compendio.py > P04_saida_verificacao_compendio.txt`)
**Quero a fundamentação de coarse-graining** → `organistica fisiologica/02_OPERADOR_FORMAL.md`
**Quero os limites do princípio de máxima potência** → `01_formulacao_variacional_MPP.md` §6

---

## 6. Primeiros passos concretos (próximas 4 semanas)

| Semana | Ação | Resultado esperado |
|---|---|---|
| **1** | Executar `P03` e `02_verificacao_numerica.py` no mesmo ambiente; instalar numpy/scipy só se necessário | Baseline reprodutível confirmado |
| **1–2** | **L2-M1:** escrever a definição operacional de $P_{use}$ e submetê-la aos 5 contra-exemplos de `otra.md` §3.3 | Definição aprovada ou refutada — de qualquer forma, resultado |
| **2–3** | Conferir as referências bibliográficas do `01_formulacao_variacional_MPP.md` (16 itens marcados "verificar edições") | Cadeia de citação íntegra antes de qualquer redação |
| **3–4** | Conferir as tabelas de $\beta_i$ da eco-exergia na fonte primária (Jørgensen & Mejer 1979; Jørgensen 1995) | Índice $Ex_{eco}$ com parâmetros justificáveis |
| **4** | **L1-M1 (início):** implementar OTRA-V com o conjunto admissível $\mathcal A$ e a dinâmica projetada, medindo as 7 métricas contra o OTRA original | Primeiro experimento da linha nuclear |

---

## 7. Regras do programa

1. **Nenhum resultado numérico é descrito como prova geral.**
2. **Todo resultado recebe rótulo:** teorema / proposição sob hipóteses / numérico / conjectura / interpretação / metáfora.
3. **Toda equação tem unidades declaradas** e o balanço fecha antes da primeira simulação.
4. **Nenhuma métrica isolada substitui o painel.** Reportar fronteiras, não escalar.
5. **Nenhum baseline é deliberadamente fraco.**
6. **A IA fica fora da base de confiança.** Base de confiança = especificação formal + verificadores pequenos + aritmética exata + checadores de certificados.
7. **Antes de alegar novidade, comparar com a literatura** e preencher a matriz objeto/hipótese/teoremas/limitações/diferença-real.
