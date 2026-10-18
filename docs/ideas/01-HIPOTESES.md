# 01 — Hipóteses testáveis (HF1–HF5)

> **Documento `docs/ideas/01`** · agente *fome-ideador* · 18/10/2026.
> Cada hipótese traz: **premissas · evidências (arquivo + referência) · falsificador · experimento mínimo (Python stdlib) · métrica · critério de sucesso/falha · esforço · prioridade**.
> **HF ≠ H4/H5 do programa** (H4 = reinvestimento; H5 = separação de escalas). IDs → `07-FONTES.md`.

## Quadro-resumo

| ID | Hipótese | Prioridade | Esforço | Lacuna/questão | Marco P02 |
|---|---|---|---|---|---|
| HF1 | $P_{use}=e\,\alpha x_1x_2$ é definição operacional que sobrevive aos 5 contra-exemplos | **MÁXIMA** | 3–5 d | L1 / G-A / Q1 | **L2-M1** |
| HF2 | H4 reenquadrado: seleção empurra à fronteira de Pareto TUR ($S\to1$) | ALTA | 5–10 d (+2–3 sem. com Ecopath) | L2 / G-B / Q2 | L1-M3 (insumo) |
| HF3 | laço $\tau\to B(\tau)\to\dot\tau$ é estável $\iff\rho(B+\mathcal D)<1$ e detectável | ALTA | 5–8 d | L8 / Q8a–Q8b | L3-M1 |
| HF4 | $\Delta_{hid}\ge0$ e escalonar com o grau de agregação em pares reais ENA | MÉDIA-ALTA | 7–12 d | L4, L10 / Q11–Q12 | L4-M4 |
| HF5 | $\mathcal R_{C_2}\circ\mathcal R_{C_1}\ne\mathcal R_{C_2\circ C_1}$ quando a etapa intermédia é **aproximada** | **ALTA** | 2–4 d | L6 / Q13 | L4-M1 |

---

## HF1 — $P_{use}=e\,\alpha\,x_1\,x_2$ operacionaliza Q1

**Enunciado [H].** No modelo de dois níveis já verificado (`P01` E-2.2, E-3.2, E-5.5; `P03` B5/B6), a potência útil do consumidor é $P_{use}=e\,\alpha\,x_1 x_2$ (corrente de conversão em biomassa nova), e a partição $P_{cap}=P_{use}+P_{maint}+P_{adapt}+D$ ($P_{adapt}=0$ quando a rede é fixa — declarado) é **mensurável** e **nunca viola** os cinco contra-exemplos físicos de `otra.md` §3.3 listados no critério L2-M1 do `P02`.

| Item | Conteúdo |
|---|---|
| **Premissas** | (a) interação é bilinear no regime de teste (`P01` E-2.2); (b) $e\in(0,1)$ é fração assimilada convertida em crescimento; (c) o balanço de massa fecha (E-1.1/E-1.2); (d) para dados Ecopath, $P_{use}\approx\sum_i P_i$ (produção), $P_{maint}\approx\sum_i R_i$ (respiração), $D\approx$ egestão + calor (colunas padrão do Ecopath) |
| **Evidências** | `P02` §4 Gargalo ("Plano B: começar com $P_{use}=e\alpha x_1x_2$ já verificado") · `05-LACUNAS` F1 (1 semana, resolve L1) · `08-SINTESE` §4 passo 1 (horas, risco muito baixo) · `R01` §5 Q1: "nenhuma operacionalização distingue simultaneamente manutenção, adaptação e dissipação" [M07, M08, M10, M23] · `R03` Parte 2 item 3: $P_{use}$ = corrente líquida específica em rede de Markov [T01] · `06-CRUZAMENTOS` C1 |
| **Falsificador (1 ou basta)** | (F1-a) existe admissível $A\in\mathcal A$ em varredura de parâmetros onde $P_{use}$ dos 5 testes passa mas o balanço E-1.2 fecha com folga > tol (criação de biomassa); (F1-b) $\sum_i a_{ij}>B_j$ ou $\alpha x_1x_2 >$ energia disponível em alguma trajetória; (F1-c) a definição é **não-observável**: nenhuma coluna do Ecopath a distingue de $D$ dentro de tolerância declarada; (F1-d) nos gráficos de estado metabólico de DeLong [M08], o ranqueamento por $P_{use}=e\alpha x_1x_2$ discorda do ranqueamento publicado |
| **Experimento mínimo** | **E1** — modelo 2 níveis + banco de 5 testes (`otra.md` §3.3) + varredura $(\alpha, e, r_1, K)$ em Python puro; depois 1 matriz Ecopath sintética de 4 compartimentos com as colunas P/Q/R/B para o teste de observabilidade |
| **Métrica** | nº de violações dos 5 testes em $10^4$ trajetórias; $\max_t |balanço|/\text{escala}$; conservação $0\le P_{use}\le P_{cap}$; separabilidade $P_{use}$ vs $D$ (razão de sinal) |
| **Critério de SUCESSO** | **0 (zero)** violações nos 5 testes; fechamento de balanço $<10^{-9}$ relativo; $P_{use}$ distinguível de $D$ e $P_{maint}$ em todas as parametrizações testadas → **L2-M1 aprovado** |
| **Critério de FALHA** | qualquer violação reproduzível (ainda que 1 em $10^4$) **ou** não-separabilidade das componentes → definição rejeitada, novo candidato necessário (resultado igualmente reportável) |
| **Esforço / prioridade** | **3–5 dias** · prioridade **MÁXIMA** (desbloqueia L1, L3, L5; `08-SINTESE` §5) |

---

## HF2 — H4 reenquadrado como saturação da fronteira de Pareto TUR

**Enunciado [H].** Em uma cadeia trófica estocástica com *local detailed balance*, a seleção empurra o sistema para a **borda** da cota TUR: o produto de incerteza observado $Q_{\text{TUR}}=\sigma\,\mathrm{Var}(J)/\langle J\rangle^2$ satisfaz $S := 2k_BT/Q_{\text{TUR}} \to 1$ em redes "selecionadas", ficando $S\ll1$ em controles. H4 deixa de ser postulado de reinvestimento e vira **hipótese de saturação mensurável**.

| Item | Conteúdo |
|---|---|
| **Premissas** | (a) cadeia de Markov contínua em NESS; (b) afinidade/dissipação $\sigma$ estimável (cota **inferior** se as afinidades não forem medidas — `R03` §2.3(ii)); (c) sem inércia/memória (declaração obrigatória; senão usar TUR semi-Markov [T24] ou driving [T08]); (d) $k_BT$ fixado em unidades reduzidas ($k_BT=1$) e declarado |
| **Evidências** | `R03` §2.5: "TUR ⇒ fronteira de Pareto; saturação é hipótese adicional e testável" · `R03` §2.1: bound ≠ ótimo, duas vezes [T13, T17] · saturação possível mas não automática [T07, T31, T32] · `05-LACUNAS` F2 (2–3 semanas; comparação Q observado vs bound em 1 rede Ecopath) · `00-MAPA` §2 H4: "reenquadramento possível, testável: Q observado vs. bound" · alerta: longe do equilíbrio a cota **cinética** pode dominar [T12] |
| **Falsificador** | (F2-a) $S>1$ com margem > tol sistemática (violação da cota → hipótese de aplicabilidade ecológica falsa ou $\sigma$ mal estimado); (F2-b) $S_{rede\ seletiva}\approx S_{controle\ aleatório}$ (nenhum sinal de seleção sobre a fronteira); (F2-c) $S$ cresce tão pouco com "seleção" que o efeito é indistinguível do ruído amostral |
| **Experimento mínimo** | **E2** — (i) simulação estocástica da cadeia 2 níveis (uniformização/Gillespie leve com `random`), medir $\langle J\rangle$, $\mathrm{Var}(J)$, $\sigma_{obs}$ → $S$; (ii) mesma métrica para 2 variantes "selecionadas" (α ajustado para $P_2$ máximo, `P01` E-5.5) vs 20 controles aleatórios; (iii) depois, 1 rede Ecopath real (F2) com $J$ = corrente de produção |
| **Métrica** | $S=2k_BT\langle J\rangle^2/(\sigma\,\mathrm{Var}(J))$; distribuição de $S$ seletivo × controle; razão cinética $S_{kin}$ (cota de [T12]) para identificar qual bound vincula |
| **Critério de SUCESSO** | $S_{seletivo}$ significativamente maior que $S_{controle}$ (p exato < 0,05 por randomização) **e** $0<S\le1$ em todas as corridas → H4 reenquadrado com primeira evidência numérica |
| **Critério de FALHA** | qualquer um de F2-a/b/c confirmado → H4 **não** pode ser salvo pela rota TUR; o programa volta ao reinvestimento derivado (`P01` E-6.2) como única rota |
| **Esforço / prioridade** | **5–10 dias** (simulação) + **2–3 semanas** (1 rede Ecopath, depende de E1) · prioridade ALTA |

---

## HF3 — Laço de transformidade endógena $\tau\to B(\tau)\to\dot\tau$ é viável e estável

**Enunciado [H].** Para a rede de 2–5 compartimentos com $b_{ji}(\tau;C)=b^0_{ji}\exp(\sum_k K_{jik}\theta_k)\exp(-\gamma[C-C_0])$ (`P01` E-9.1), existe região **não-vazia** de $K,\gamma$ em que o ponto fixo $Y=e+B(Y)Y$ converge, $\rho(B+\mathcal D)<1$ (estabilidade local, E-9.3) e $\tau$ difere do modelo linear em magnitude **detectável** (≥1%), com $K=0,\gamma=0$ recuperando **exatamente** o linear.

| Item | Conteúdo |
|---|---|
| **Premissas** | (a) regras de contabilidade declaradas (forma Leontief `P01` E-7.8 + divisão de coprodutos assumida — `06-CRUZAMENTOS` C3, item 3); (b) $Q_k$ (fluxo de energia) tratado como **constante no primeiro passe** (limitação declarada, `Acoplamento…` §5); (c) forma funcional exponencial = escolha de modelagem, não teorema (`P02` L3 Riscos) |
| **Evidências** | `R02` §2: laço fechado **sem precedente localizado**; "endogenous transformity" = 0 resultados indexados · $\tau$ dinâmica só como *saída* [E09]; efeito medido da topologia sobre $\tau$ [E10]; "emergy não é estado observável" [E04] (a favor: é derivada, logo endogeneizável); Giampietro [E24] · janela institucional: "insufficient dynamic modeling capabilities" [E01] · `P01` E-9.1…E-9.6 (Proposições 1–6, exemplos verificados: $b_{21}=0{,}094285835$, −5,71% vs. linear; $\rho=0{,}273861<1$) · `P03` B9 já confere esses números |
| **Falsificador** | (F3-a) para **toda** parametrização em faixa declarada ($|K|\le k_{max}$, $|\gamma|\le\gamma_{max}$) $\rho(B+\mathcal D)\ge1$ → laço inviável; (F3-b) o ponto fixo não converge (resíduo $>10^{-10}$ após $10^5$ iterações) na maior parte da faixa; (F3-c) $\Delta\tau$ entre $K\ne0$ e $K=0$ é $<10^{-3}$ relativo (indistinguível de zero numérico) — a endogeneia não muda nada mensurável |
| **Experimento mínimo** | **E3** — Picard $Y^{(n+1)}=e+B(Y^{(n)})Y^{(n)}$ com damping; $\rho$ por iteração de potência; Jacobiano analítico $2\times2$ (raízes do polinômio característico) para conferir $\rho$; varredura $K_{211}\in[-1,1]$, $\gamma\in[-1,1]$; comparar **3 formas funcionais** com mesmo nº de parâmetros (exponencial × potência × racional) |
| **Métrica** | $\rho(B+\mathcal D)$; resíduo do ponto fixo; $u^\top\mathcal Dv/(u^\top v)$ (sinal da correção espectral); $\max|\Delta\tau/\tau|$ vs. linear; nº de pontos fixos (multiestabilidade, E-9.5) |
| **Critério de SUCESSO** | região estável **não vazia** com volume ≥10% da faixa varrida; $\rho_{num}$ = $\rho_{analítico}$ com erro $<10^{-9}$; $\Delta\tau$ detectável ≥1%; $K=0\Rightarrow$ igualdade exata com E-7.8 → **L3-M1 parcial aprovado** |
| **Critério de FALHA** | qualquer um de F3-a/b/c → a endogeneidade, tal como modelada, não é viável/detectável; reportar e comparar formas alternativas antes de descartar (mitigação do `P02` L3) |
| **Esforço / prioridade** | **5–8 dias** · prioridade ALTA (janela [E01]; sem precedente) |

---

## HF4 — $\Delta_{hid}\ge0$ e é calibrável com pares reais ENA (fina × agregada)

**Enunciado [H].** Para pares documentados (rede fina, sua agregação taxonômica/espacial), a irreversibilidade oculta $\Delta_{hid}=\dot S_{micro}-\dot S_{macro}$ (`P01` E-11.8) é **não-negativa** e **cresce com o grau de agregação**, e a diferença nos índices ENA ($\Delta$FCI, $\Delta A$, $\Delta$TST) é a assinatura observável dessa perda — calibrando o certificado da Q12 com dados reais.

| Item | Conteúdo |
|---|---|
| **Premissas** | (a) Markovização declarada $k_{ij}=f_{ij}/x_i$ (necessária para usar E-11.8 em rede ENA — rótulo **[N] sob hipótese**, nunca [T]); (b) pares fina/agregada com **mesma fronteira** (se a fronteira muda, isolar o efeito); (c) não-negatividade só pode ser alegada **dentro** do modelo usado (`P01` E-11.8, regra) |
| **Evidências** | `06-CRUZAMENTOS` C2 (a ponte ENA × TUR coarse-graining **não foi construída**) · `R04` §4: agregação altera FCI/TST/A [N29, N30, N31] · $\Delta_{hid}$ com cotas formais [T22, T23] — **concorrência direta a vencer** · lumpability exata raríssima [N15]; limites de erro [N16, N28] · `05-LACUNAS` L10 ("ferramenta existe, aplicação ecológica não") e F6 (3 modelos Ecobase) |
| **Falsificador** | (F4-a) $\Delta_{hid}<0$ em algum par com margem > tol → não-negatividade **não** vale fora das hipóteses (mitigação já escrita no risco L4 do `P02`: provar no modelo ou remover a palavra "perdida"); (F4-b) $\Delta_{hid}$ não cresce com a agregação (sem escala); (F4-c) $\Delta$FCI/$\Delta A$ explicados por mudança de fronteira, não por perda microscópica |
| **Experimento mínimo** | **E4** — 1º passe sintético (redes 6→3→2 compartimentos geradas, com gerador micro conhecido → $\dot S_{micro}$ exato); 2º passe com 1 par real (enaR dataset de exemplo [G01] ou Ecobase [G09], baixado e **arquivado com hash**, F10 de `05-LACUNAS`) |
| **Métrica** | $\Delta_{hid}$; $\Delta$FCI, $\Delta A$, $\Delta$TST por nível de agregação; monotonicidade de $\Delta_{hid}$ vs nº de microestados fundidos; intervalo $[\underline{\dot S},\overline{\dot S}]$ (Q12) |
| **Critério de SUCESSO** | $\Delta_{hid}\ge0$ em 100% dos pares com margem $>10^{-9}$ **e** tendência monotônica crescente com a agregação **e** $\Delta$FCI/ΔA medidos dentro do intervalo Q12 → primeiro calibrador de $\Delta_{hid}$ com dados ENA |
| **Critério de FALHA** | F4-a confirmado (com refutação robusta) → reenquadrar como "discrepância de inferência" e **remover** a alegação de perda; F4-c → a ponte ENA×Δ_hid não é válida como estava |
| **Esforço / prioridade** | **7–12 dias** (sintético + 1 par real) · prioridade MÉDIA-ALTA · depende de dados (F5/F6) |

---

## HF5 — Não-comutatividade $\mathcal R_{C_2}\circ\mathcal R_{C_1}\ne\mathcal R_{C_2\circ C_1}$ (Q13)

**Enunciado [H] (Q13).** Dado um gerador microscópico $L$ e duas rotas de agregação para a mesma escala final, quando **a etapa intermédia é aproximada** (primeiro estágio descarta correlações/memória), os geradores macro resultantes diveruem: $d\big(\mathcal R_{C_2}(\mathcal R_{C_1}(L)),\mathcal R_{C_2\circ C_1}(L)\big)>\epsilon$. Quando **ambas as etapas são exatas** (lumpability forte em cascata), as rotas **coincidem** ($d\approx0$) — esta é a condição de controle que valida a implementação.

| Item | Conteúdo |
|---|---|
| **Premissas** | (a) $L$ é gerador válido (linhas nulas somam 0, fora da diagonal ≥0); (b) partições encadeadas $C_1$ (mais fina) e $C_2$ (mais grossa) com $C_2\circ C_1$ definida; (c) a etapa "aproximada" usa gerador efetivo ajustado por mínimos quadrados (rótulo explícito $L_{eff}$ **aproximado**, `P01` E-11.4); (d) distância $d$ = norma-máxima relativa dos geradores **+** erro de trajetória no mesmo $\mu_0$ (a métrica ainda precisa ser definida — `P01` E-11.11 declara isso aberto) |
| **Evidências** | `P01` E-11.11 **[C]** (Conjectura B: $\le\epsilon$ sob variáveis-resumo suficientes) · `R04` §4 Q13: "**não encontrei tratamento direto**" (busca incompleta declarada) · `05-LACUNAS` L6: busca negativa replicada em 2 rodadas = **oportunidade** · `08-SINTESE` §3.1: Q13 é o item nº 1 de originalidade · baseline: contraexemplo de não-fechamento 4×4 já verificado (`P01` E-11.6; `P03` B11) · **matriz comparativa obrigatória** contra Iwasa [N14, N25], Buchholz [N13], MacKay [N15], Michel & Siegle [N16], Cardelli [N27] |
| **Falsificador** | (F5-a) $d\approx0$ (≤1e-9) em **todo** caso aproximado testado → a conjectura é falsa na classe testada (ou o operador aproximado escolhido é insuficientemente "aproximado"); (F5-b) $d>0$ no **controle exato-exato** → implementação errada (falsifica o código, não a hipótese — etapa obrigatória antes de qualquer resultado) |
| **Experimento mínimo** | **E5** — gerador 8×8 (variante do 4×4 de E-11.6); rota A: $8\to4\to2$ (2ª etapa pode ser exata ou LS); rota B: $8\to2$ direto; controle exato-exato; varredura de assimetria de taxas ($\text{spread}$ de E-11.6) e de janela $\Delta t$ |
| **Métrica** | $d_{rel}=\|L_A-L_B\|_{\max}/\|L_B\|_{\max}$; erro de trajetória $\max_{t\le T}\|\nu_t^A-\nu_t^B\|_1$; diferença de $\dot S$ e de FCI entre as rotas; sensibilidade a $\Delta t$ |
| **Critério de SUCESSO** | controle exato: $d\le10^{-9}$ **e** caso aproximado: $d\ge10^{-4}$ em ≥1 família de parâmetros, reproduzível com 3 sementes → primeiro contraexemplo numérico publicável de Q13 + fronteira empírica de $\epsilon$ |
| **Critério de FALHA** | F5-a confirmado com potência amostral adequada → publicar como **teorema negativo** ("rotas exatas compostas são consistentes; a não-comutatividade exige perda na etapa intermédia") — resultado também vale (rótulo [T]/[N] conforme a prova) |
| **Esforço / prioridade** | **2–4 dias** · prioridade **ALTA** (maior inédito / menor esforço) |

---

## Nota de honestidade epistêmica

Nenhuma das cinco hipóteses é deduzida da literatura; todas são **propostas testáveis** ancoradas em evidência documentada. Onde a base diz "não localizado" (Q13, laço τ), a novidade é **provisória** e depende da matriz comparativa (`P00` §7.7) **antes** de qualquer alegação em texto destinado à publicação.
