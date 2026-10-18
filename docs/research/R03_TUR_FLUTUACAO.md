# R03 — Bibliografia TUR / Teoremas de Flutuação — Linha L2

> *Arquivo renomeado de `BIBLIO_TUR_FLUTUACAO_L2.md` para `docs/research/R03_TUR_FLUTUACAO.md` (18/10/2026). Conteúdo inalterado.*

> **Documento de pesquisa bibliográfica** · 18/10/2026 · agente de pesquisa
> Objetivo: avaliar se um "ótimo de potência" pode ser derivado de teoremas de termodinâmica estocástica (TUR, teoremas de flutuação) em vez de postulado adaptativo (H4).
> **Verificação:** todos os DOIs abaixo foram conferidos via metadados do arXiv (campo `arxiv:doi`/`journal_ref`) exceto quando marcado "DOI não verificado".

---

## Parte 1 — Referências anotadas (15)

### Eixo (a): TUR e teoremas de flutuação de produção de entropia

**[1] Barato, A. C. & Seifert, U. (2015).** *Thermodynamic Uncertainty Relation for Biomolecular Processes.* Physical Review Letters 114(15), 158101. DOI: 10.1103/PhysRevLett.114.158101 · arXiv:1502.05944
Artigo fundador. Prova que, em estado estacionário de um processo de Markov, a dispersão de qualquer corrente observável (número de moléculas produzidas, passos de um motor) é limitada inferiormente pelo custo térmico: uma incerteza relativa ε exige pelo menos **2k_BT/ε²** de dissipação, independentemente do tempo de observação. Método: decomposição da função geratriz e limitação via soma sobre estados intermediários. **Condições:** processo de Markov em rede finita, estado estacionário (NESS), balanceamento detalhado local (local detailed balance), corrente definida por saltos. É uma **desigualdade (limite inferior)**, não um princípio de otimização.

**[2] Gingrich, T. R., Horowitz, J. M., Perunov, N. & England, J. L. (2016).** *Dissipation Bounds All Steady-State Current Fluctuations.* Physical Review Letters 116, 120601. DOI: 10.1103/PhysRevLett.116.120601 · arXiv:1512.02212
Generalização forte: prova um **limite tipo linear-response sobre a função de grande desvio** das correntes, válido arbitrativamente longe do equilíbrio — as flutuações de corrente nunca são mais prováveis do que as previstas por análise linear-response. A TUR (variância) é corolário de pequenas flutuações. Método: teoria de grande desvio para processos de salto de Markov; cota quadrática na função taxa. É a ponte formal entre o regime de flutuações Gaussianas (perto do equilíbrio) e o regime de grandes flutuações.

**[3] Esposito, M. & Van den Broeck, C. (2011).** *Second Law and Landauer Principle Far from Equilibrium.* EPL 95, 40004. DOI: 10.1209/0295-5075/95/40004 · arXiv:1104.5165
Precursor direto da TUR: estende a desigualdade de segunda lei para driving arbitrário e a decomposição entropia adiabática/não-adiabática (com Van den Broeck, PRE 82, 011143/011144, 2010). Foi esse formalismo que permitiu a Horowitz–Esposito e outros construírem a geração seguinte de limites. **Nota:** o resultado "Horowitz–Esposito" mais relevante para a L2 não é um TUR, mas a formulação da segunda lei com fluxo contínuo de informação (PRX 4, 031015, 2014, DOI 10.1103/PhysRevX.4.031015, URL APS conferida) e a decomposição adiabática/não-adiabática, que fornece o "ledger" de irreversibilidade usado depois em inferência termodinâmica.

**[4] Pietzonka, P., Barato, A. C. & Seifert, U. (2016).** *Universal Bounds on Current Fluctuations.* Physical Review E 93, 052145 (DOI: 10.1103/PhysRevE.93.052145) e *Affinity- and topology-dependent bound on current fluctuations.* J. Phys. A 49, 34LT01 (DOI: 10.1088/1751-8113/49/34/34LT01) · arXiv:1512.01221; 1605.07542
Quatro cotas universais **além do regime Gaussiano**. A cota parabólica universal depende só da produção de entropia média; uma cota mais forte (aqui provada) depende das **afinidades cíclicas e da topologia da rede**. Método: decomposição da rede em ciclos independentes com afinidade e corrente positivas. Relevante: fornece a desigualdade "em termos medíveis" que a L2-M3 pede para separar regimes, e mostra que a *topologia* entra explicitamente no limite — antecipando o programa de L3 (estrutura como estado).

**[5] Dechant, A. & Sasa, S. (2020/2021).** *Fluctuation-response inequality out of equilibrium.* Phys. Rev. Lett. 125, 120603 (DOI não verificado nesta sessão; arXiv:1804.08250 v3) — e *Improving thermodynamic bounds using correlations.* Phys. Rev. X 11, 041061 (2021). DOI: 10.1103/PhysRevX.11.041061
Deriva uma **inequação fluctuação-resposta (FRI)** geral: a magnitude da resposta a uma perturbação é limitada superiormente pelas flutuações do observável não perturbado vezes a divergência de Kullback–Leibler entre as dinâmicas. A TUR emerge como caso especial (perturbação proporcional à velocidade média). Crucialmente, o artigo de 2021 mostra que a FRI/TUR pode ser **saturada longe do equilíbrio** quando se usam correlações entre observáveis (demonstrado em F₁-ATPase). É a ferramenta formal mais próxima de uma "teoria da resposta" para L1.

**[6] Koyuk, T. & Seifert, U. (2020).** *Thermodynamic Uncertainty Relation for Time-Dependent Driving.* Physical Review Letters 125, 260604. DOI: 10.1103/PhysRevLett.125.260604 · arXiv:2005.02312
Estende a TUR para driving arbitrário no tempo, estado inicial arbitrário e **para variáveis de estado** (não só correntes). Verificado em desdobramento de proteína e partículas coloidais em armadilha laser. **Condições explícitas:** ainda processo de Markov; o termo entrópico torna-se soma de taxas locais ponderadas por uma distribuição efetiva. É o resultado que torna a TUR aplicável a sistemas que **não** estão em NESS — condição que ecosistemas reais (perturbados) satisfariam.

**[7] Pietzonka, P. (2022).** *Classical Pendulum Clocks Break the Thermodynamic Uncertainty Relation.* Physical Review Letters 128, 130606. DOI: 10.1103/PhysRevLett.128.130606 · arXiv:2110.02213
**Violação explícita:** um relógio de pêndulo clássico (graus de liberdade subamortecidos + mecanismo de escape) quebra a TUR, mesmo em equilíbrio térmico. Ver também Chun, Fischer & Seifert, PRE 99, 042128 (2019), DOI 10.1103/PhysRevE.99.042128, que mostra violação com campo magnético. **Condições de validade negativas:** TUR não vale, em geral, para dinâmica **subamortecida** (inércia relevante), campos magnéticos ou "relógios" internos. Essencial para o ceticismo: qualquer derivação ecológica deve declarar explicitamente a ausência de inércia/memória.

### Eixo (b): Custo dissipated × precisão em redes markovianas

**[8] Seifert, U. (2017).** *Stochastic thermodynamics: From principles to the cost of precision.* Physica A 498, 51–65. DOI: 10.1016/j.physa.2017.10.024 · arXiv:1707.03759
Notas de curso: desenvolve a estocástica termodinâmica de redes de Markov biomoleculares até o trade-off custo–precisão, com ilustrações em motores moleculares, relógios Brownianos e redes enzimáticas. **Útil como base formal única para a L2**: define produção de entropia por trajetória, função geratriz de grande desvio e as cotas universais. Mostra explicitamente como fazer *inferência termodinâmica* de propriedades ocultas — exatamente o tipo de operação que L4 (Δ_hid) precisa.

**[9] Barato, A. C. & Seifert, U. (2015).** *Universal Bound on the Fano Factor in Enzyme Kinetics.* J. Phys. Chem. B 119, 6555. DOI: 10.1021/acs.jpcb.5b01918 · arXiv:1505.03450
Cota inferior para o fator de Fano (dispersão de produto enzimático) em função da afinidade, estendida de redes unícíclicas a arbitrárias multícíclicas, restringindo o "comprimento efetivo" (nº de estados / nº de produtos) dos ciclos. É a forma mais concreta de trade-off custo–precisão aplicada a cinética enzimática, e mostra como **parâmetros de rede** (comprimento de ciclo) controlam o custo de precisão.

**[10] Di Terlizzi, I. & Baiesi, M. (2019).** *Kinetic uncertainty relation.* J. Phys. A 52, 02LT03. DOI: 10.1088/1751-8121/aaee34 · arXiv:1809.06410
Resultado contraponto importante: as flutuações relativas são limitadas pela **atividade dinâmica média** (nº de saltos), não só pela dissipação. A restrição termodinâmica (TUR) é mais relevante **perto do equilíbrio**; a cinética é o fator limitante **longe do equilíbrio**. Ilustração: dinâmica predador–presa **irreversível** — dos pouquíssimos usos diretos de relações de incerteza em sistemas ecológicos. **Implicação incômoda para L2:** ecosistemas são tipicamente forçados longe do equilíbrio, regime em que a cota termodinâmica pode não ser a restrição vinculante.

**[11] Song, Y. & Hyeon, C. (2021).** *Thermodynamic uncertainty relation to assess biological processes.* J. Chem. Phys. 154, 130901. DOI: 10.1063/5.0043671 · arXiv:2101.03673
Revisão sistemática dos trade-offs velocidade/flutuação/custo em processos biológicos, usando o "produto de incerteza" Q (≥ 2k_BT) como métrica de quão ótimos são. Achado central: processos-chave operam **próximos da condição de Michaelis [S]≈K_M**, onde Q é **subótimo**; motores moleculares e maquinários de produção de biomassa são "semi-otimizados". Companheiros: Hwang & Hyeon, JPCL 9, 513 (2018), DOI 10.1021/acs.jpclett.7b03197 (kinesina-1 atinge o limite ~4 pN), e Song & Hyeon, JPCL 11, 3136 (2020), DOI 10.1021/acs.jpclett.0c00545 (replicação de DNA/ribossomo perto do limite). **Evidência empírica de que a saturação do bound ocorre mas não é automática.**

### Eixo (c): Ponte com otimização de potência e modelos biológicos/ecológicos

**[12] Shiraishi, N., Saito, K. & Tasaki, H. (2016).** *Universal trade-off relation between power and efficiency for heat engines.* Physical Review Letters 117, 190601. DOI: 10.1103/PhysRevLett.117.190601 · arXiv:1605.00356
Prova um limite inferior universal para a dissipação em termos do quadrado da corrente de calor, estabelecendo que corrente não-nula implica dissipação, e daí um **trade-off universal entre eficiência e potência**: um motor com potência não-nula **nunca** atinge a eficiência de Carnot, arbitrativamente longe do equilíbrio, sem supor simetria do modelo. É o resultado mais próximo de uma *derivação* (em vez de postulado) da incompatibilidade potência × eficiência — formaliza o Corolário C1 do P02.

**[13] Kwon, E., Park, J.-M., Lee, J. S. & Baek, Y. (2023).** *Unified Hierarchical Relationship Between Thermodynamic Tradeoff Relations.* arXiv:2311.01098 (publicação em periódico não confirmada nesta sessão)
Mostra que existe uma **hierarquia unificada**: uma TUR estendida (XTUR) sobre observáveis gerais implica a TUR e o limite entrópico, que por sua vez implicam o **trade-off potência–eficiência** e o limite de velocidade clássico, para sistemas de Langevin e de saltos de Markov. Se correto e robusto, dá à ponte "TUR → potência" estrutura teórica explícita: o trade-off potência/eficiência é **consequência** da TUR, não uma assume paralela. Marcar como "a conferir" (preprint).

**[14] Owen, J. A., Gingrich, T. R. & Horowitz, J. M. (2020).** *Universal thermodynamic bounds on nonequilibrium response with biochemical applications.* Physical Review X 10, 011066. DOI: 10.1103/PhysRevX.10.011066 · arXiv:1905.07449
Igualdades e desigualdades que restringem a **resposta** (sensibilidade) de estados estacionários arbitrariamente longe do equilíbrio em termos da força do driving. Aplicado a dois motivos bioquímicos (sensing/proofreading). **Este é o resultado mais diretamente aproveitável para L1**: fornece o custo energético mínimo de *responsividade* — i.e., uma forma rigorosa de pensar o termo C_adapt e a sensibilidade da rede a perturbações, ligando a dissipação à capacidade de resposta.

**[15] Marsland, R., Cui, W. & Horowitz, J. M. (2019).** *The Thermodynamic Uncertainty Relation in Biochemical Oscillations.* J. R. Soc. Interface 16, 20190098. DOI: 10.1098/rsif.2019.0098 · arXiv:1901.00548
Aplica a TUR a relógios bioquímicos: para dado orçamento de energia livre, a TUR dá a flutuação mínima possível do período. **Achado-chave para o ceticismo:** modelos computacionais de relógios bioquímicos reais ficam **várias ordens de grandeza acima** do ótimo, por terem poucos estados internos por molécula e afinidade alta; a precisão ótima só é aproximaada aumentando o nº de estados internos. É a demonstração de que **a existência de um bound não implica que o sistema o atinja** — contraexemplo empírico direto a qualquer inferência "bound ⇒ ótimo".

### Referências complementares (curtas)

| Ref | Dados | Nota |
|---|---|---|
| Horowitz & Gingrich (2020) | *Thermodynamic uncertainty relations constrain non-equilibrium fluctuations*, Nature Physics 16, 15. DOI 10.1038/s41567-019-0702-6 (conferido por URL do laboratório; **DOI não verificado por metadado**) | Revisão-padrão do campo; condições de validade e aplicações. |
| Horowitz & Gingrich (2017) | PRE 96, 020103. DOI 10.1103/PhysRevE.96.020103 | Prova da TUR em **tempo finito** para correntes em NESS (antes só assintótico). |
| Pietzonka, Ritort & Seifert (2017) | PRE 96, 012101. DOI 10.1103/PhysRevE.96.012101 | Generalização finita-tempo; aplicada a armadilha laser. |
| Koyuk & Seifert (2021) | J. Phys. A 54, 414005. DOI 10.1088/1751-8121/ac231f | Qualidade da TUR para driving rápido/lento; pode ser **saturada** em driving rápido. |
| Gingrich, Rotskoff & Horowitz (2017) | J. Phys. A 50, 184004. DOI 10.1088/1751-8121/aa672f | TUR sob **coarse-graining espacial**: flutuações de correntes grosseiras limitam inferiormente a dissipação total **incluindo a oculta**; a estreiteza depende da resolução. → âncora formal direta para Δ_hid de L4. |
| Bisker, Polettini, Gingrich & Horowitz (2017) | J. Stat. Mech. 093210. DOI 10.1088/1742-5468/aa8c0d | Particiona a produção de entropia total em parcial observável + oculta, ambas com teoremas de flutuação. |
| Ertel, van der Meer & Seifert (2022) | PRE 105, 044113. DOI 10.1103/PhysRevE.105.044113 | TUR para processos **semi-Markov** (memória); violação diagnostica coarse-graining incoerente com Markov subjacente. |
| Tomè & de Oliveira (2024) | *Stochastic thermodynamics of ecosystems*, arXiv:2405.19535 (**preprint; publicação não confirmada**) | Modelo estocástico predador–presa com alimentação unidirecional; calcula taxas de produção de entropia coerentes com a dinâmica determinística. O mais próximo existente de uma termodinâmica estocástica de redes tróficas. |
| Mohite & Rieger (2025/26) | arXiv:2504.10515; DOI 10.1103/mqpg-4l5h | TUR, relações de flutuação e de Onsager para interações **não-recíprocas** (actio≠reactio) — classe que contém dinâmicas tipo Lotka–Volterra assimétricas e redes de reação. Abre caminho formal para TUR em competição ecológica. |
| Erdman, Rolandi, Abiuso, Perarnau-Llobet & Noé (2023) | Phys. Rev. Research 5, L022017. DOI 10.1103/PhysRevResearch.5.L022017 | **Fronteiras de Pareto** potência × eficiência × flutuações via reinforcement learning — metodologia diretamente transferível para L1-M3. |

---

## Parte 2 — Síntese crítica: TUR otimiza ou só limita?

**Resposta curta: os teoremas dão apenas limites inferiores de dissipação (ou equivalentemente, limites superiores de precisão para um dado custo). Eles não otimizam e não selecionam estado algum.**

**2.1 O que os teoremas afirmam de fato.** Toda a família TUR tem a forma σ ≥ 2⟨J⟩²/Var(J) (ou suas generalizações [4][6]): para uma corrente dada, há um **custo mínimo** de dissipação; para um orçamento de dissipação dado, há uma **precisão máxima**. Isso é uma restrição de segunda lei refinada — **elimina configurações**, não escolhe entre as sobreviventes. Nenhum dos 15 artigos deriva dinâmica de seleção, crescimento ou maximização. O erro clássico "bound ⇒ ótimo" é explicitamente refutado pela evidência empírica: relógios bioquímicos reais ficam **ordens de grandeza** acima do bound [15], e enzimas operam em condição onde a métrica de otimidade é subótima [11].

**2.2 Onde a ponte formal funciona.** A ponte não é "TUR ⇒ ótimo de potência", mas **"TUR ⇒ fronteira de Pareto"**, e o ponto de saturação é aí uma hipótese adicional e testável:

1. **Restrição estrutural derivada (não postulada):** [12] prova que potência não-nula ⟹ nunca máxima eficiência, e [13] mostra que esse trade-off potência–eficiência é consequência hierárquica de uma TUR estendida. Isso **deriva** o Corolário C1 ("potência e eficiência são critérios diferentes") em vez de postulá-lo — resultado substantivo para L2.
2. **Custo de responsividade:** [14] fornece limites universais à resposta longe do equilíbrio, dando conteúdo físico ao termo C_adapt do balanço P_cap = P_use + P_maint + P_adapt + D e ligando dissipação à capacidade adaptativa — suporte direto ao Corolário C2 e a Q5/Q6.
3. **Identificação de P_use:** em uma rede de Markov com balanceamento detalhado local, P_use pode ser identificado com uma **corrente líquida específica** (produção de biomassa), e a TUR então restringe Var(J)/⟨J⟩² em função de σ_total. A definição é dimensionalmente consistente e observável — avanço real sobre a indeterminação apontada em `otra.md` §3.1. **Mas:** [10] adverte que longe do equilíbrio a restrição vinculante pode ser a **atividade cinética**, não a dissipação — ou seja, em regimes típicos de ecossistema, a TUR pode não ser o gargalo.
4. **Saturação como critério, não como consequência:** [5][11] mostram que a saturação acontece (com correlações apropriadas, ou em certos regimes de carga) mas **não automaticamente**. Seleção natural poderia empurrar designs à saturação — mas isso é uma hipótese sobre seleção (H4!), não um teorema de termodinâmica.

**2.3 Onde a ponte quebra.** (i) **Passo de seleção ausente:** TUR é restrição sobre estados; H4 é dinâmica sobre designs. Nenhum teorema de flutuação contém um operador de seleção. Logo **TUR não substitui H4; apenas restringe a classe sobre a qual H4 age.** (ii) **Afinidades desconhecidas:** a TUR exige conhecer as afinidades (potenciais químicos de todas as espécies) para avaliar σ — em ecologia de campo isso é precisamente o que não se mede; só se obtém um **limite inferior** de σ a partir de correntes observadas [2][6], com estreiteza que se degrada com o coarse-graining [Gingrich-Rotskoff-Horowitz]. (iii) **Fora do domínio de validade:** inércia, memória, campos e "relógios internos" quebram a TUR [7]; ecosistemas têm estoques com inércia e delays — é obrigatório usar as versões semi-Markov [Ertel et al.] ou de driving dependente do tempo [6] e declarar as hipóteses. (iv) **Bound inferior não gera máximo:** a TUR é cônica na direção oposta a uma otimização — ela pune precisão excessiva, não a promove; para "maximizar potência" precisa-se de um orçamento de dissipação **fixado de fora** (exogeneamente) e da alegação (não-teorema) de saturação.

**2.5 Veredito.** É **parcialmente plausível** — não como derivação de um princípio otimizador, mas como derivação de uma **fronteira de Pareto** dentro da qual o "ótimo de potência" se torna uma **posição condicional** (dependente do orçamento de dissipação e do grau de saturação). Isso é estruturalmente compatível com a formulação condicional do P02 (questão mestra) e com o Corolário C5 (fronteiras de Pareto). O que **não** é plausível: derivar da TUR sozinha que sistemas ecológicos *maximizam* potência. Nesse ponto o programa continua dependente de H4, agora **mais bem caracterizado**: H4 é a hipótese de que a seleção empurra o sistema para a fronteira de Pareto, não para o interior dela. Essa é uma formulação mais defensável e diretamente testável (comparar Q observado contra o bound, como [11][15] fazem) do que o postulado original.

---

## Parte 3 — Mapeamento para as questões da linha L2 (P02)

| Questão | Veredito | Evidência |
|---|---|---|
| **Q1** — definição operacional de P_use mensurável | **Suporte parcial / aberta** | A TUR dá definição rigorosa e observável de **corrente** J e de **dissipação** σ, e o custo 2k_BT/ε² [1]. P_use = corrente de produção de biomassa é dimensionalmente consistente. **Mas:** separar P_use de D/P_maint/P_adapt não é fornecido pela TUR (ela limita σ_total); o balanço P_cap = P_use+P_maint+P_adapt+D precisa de ledger adicional [Bisker et al.]. |
| **Q2** — derivação de H4 (reinvestimento) | **Refutada como rota; parcialmente reenquadrada** | Nenhum teorema de flutuação deriva dinâmica de seleção/reinvestimento. A TUR **não** substitui H4. Reenquadramento útil: H4 = hipótese de **saturação** da fronteira de Pareto; verificável comparando Q observado ao bound [11][15]. |
| **Q3** — condições exatas de validade do MPP; fronteira taxa × rendimento | **Suporte metodológico forte; resposta analítica direta ausente** | A literatura TUR oferece o **modelo** de como enunciar condições de validade enumeráveis (Markov, LDB, NESS/driving, tempo finito) e suas **falhas documentadas** [7]. [10] prevê regime-análogo: perto do equilíbrio = limitado por dissipação; longe = limitado por atividade — mapeia qualitativamente na fronteira "limitado por rendimento × limitado por taxa", mas **não** caracteriza a fronteira do MPP analiticamente. |

### Implicações para outras linhas (secundário)

- **L1 (Q5/Q6):** [14] (bounds de resposta) + [5] (FRI) fornecem a base para o teorema-alvo de adaptação robusta e para a correção em σ²; [Erdman et al.] fornece metodologia de fronteira de Pareto multi-objetivo já testada.
- **L4 (Q12):** [Gingrich-Rotskoff-Horowitz 2017] + [Bisker et al. 2017] dão exatamente o certificado de irreversibilidade oculta Δ_hid com limites inferior/superior e dependência da resolução — **concorrência direta que deve ser levada em conta na mitigação de risco da L4** ("ORE-F pode não ser original").
- **L3 (topologia):** [4] mostra afinidades e topologia entrando explicitamente no bound — precedente para o tensor K de L3.
- **Alerta de originalidade:** o par "Tomè & de Oliveira 2024 (ecossistemas estocásticos)" + "Mohite & Rieger (não-recíproco)" + "Di Terlizzi & Baiesi (predador–presa)" já cobre parte do terreno que L2/L5 poderiam pretender. A lacuna real e ainda aberta é a **ponte TUR ↔ potência útil em rede trófica com balanço de manutenção** — nenhuma referência localizada a trata.

---

### Método e limites desta revisão
- Fonte primária: API do arXiv (metadados conferidos campo a campo); buscas web complementares quando disponíveis.
- **Nenhuma referência foi inventada**; preprints sem publicação confirmada estão explicitamente marcados.
- Limitação: não foi feita busca em Web of Science/Scopus; contagem de citações é aproximada (extraída de fragmentos de busca). O escopo foi TUR e imediações — teoremas de flutuação "clássicos" (Jarzynski, Crooks, deformed FD) foram tratados apenas como pano de fundo, pois a pergunta da L2 é sobre trade-offs, não sobre FTs em si.
