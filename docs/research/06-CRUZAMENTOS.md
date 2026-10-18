# 06 — Cruzamentos: conexões inexploradas entre temas

> **Documento 06** · 18/10/2026 · biblio-profundo. IDs → `07-FONTES.md`. Os 4 cruzamentos pedidos + 4 extensões naturais.

## C1. TUR × rede trófica — $P_{use}$ como corrente observável

**A conexão.** Em uma rede de Markov com local detailed balance, $P_{use}$ pode ser identificado com uma **corrente líquida específica** (produção de biomassa), e a TUR restringe $\mathrm{Var}(J)/\langle J\rangle^2$ em função da dissipação total [T01, T02]. Isso dá a Q1 aquilo que a literatura ecológica não deu: uma definição de potência **dimensionalmente consistente e observável**.

**O que já existe:** TUR fundadora [T01, T02]; cotas com topologia/afinidades explícitas [T04, T05, X01]; aplicação a ecossistemas (predador–presa estocástico) [T25]; interações não-recíprocas (actio≠reactio — classe que contém Lotka–Volterra assimétrico) [T26, X02].

**O que falta (a lacuna real):** nenhuma referência localizada trata a **ponte TUR ↔ potência útil em rede trófica com balanço de manutenção** ($P_{cap}=P_{use}+P_{maint}+P_{adapt}+D$). Os problemas concretos: (i) $\sigma_{total}$ exige afinidades não medidas em campo → só cota inferior [T02]; (ii) longe do equilíbrio a restrição vinculante pode ser cinética [T12]; (iii) a TUR não contém operador de seleção — não substitui H4, apenas restringe a classe sobre a qual H4 age [T01, T14].

**Como explorar (concreto):** tomar uma rede Ecopath [G03, G09], identificar 1 corrente de produção como $J$, aplicar a cota [T01] e a cota topológica [T05], e medir o grau de saturação (padrão de [T13, T17]). Resultado: primeiro teste de saturação TUR em rede trófica — serviria a Q1 e ao reenquadramento de H4.

## C2. Lumpability × ENA — agregação altera FCI/A; dados reais para $\Delta_{hid}$

**A conexão.** A ENA demonstrou **empiricamente** que FCI, TST e A de uma rede agregada não são os mesmos objetos da rede fina [N29, N30, N31]. A teoria TUR de coarse-graining demonstrou **formalmente** que correntes grosseiras limitam inferiormente a dissipação total incluindo a oculta, com estreiteza dependente da resolução [T22, T23]. A lumpability diz **quando** a agregação é exata (raríssimo) [N15] e o estado da arte dá limites formais de erro [N16, N28].

**A síntese inexplorada:** $\Delta_{hid}$ — o certificado de irreversibilidade oculta da Q12 — pode ser **calibrado com pares reais (rede fina, rede agregada) da ENA**: a diferença nos índices é a assinatura observável da irreversibilidade escondida pela agregação. Nenhuma das duas literaturas (ENA e TUR coarse-graining) cita a outra — a ponte não foi construída.

**Como explorar:** usar os pares documentados em [N29, N30, N31] + enaR [G01] para computar, para cada par, (i) $\Delta$FCI, $\Delta$A, $\Delta$TST medidos e (ii) o intervalo $[\underline{\dot S},\overline{\dot S}]$ da Q12 por otimização convexa; testar se $\Delta_{hid}\ge0$ se sustenta fora das hipóteses (mitigação já escrita no risco L4).

## C3. Emergy × endogeneidade — τ nunca é estado realimentado

**A conexão.** A L3 propõe fechar $\tau\to B(\tau)\to W\to C\to B$. Os precedentes fortes **não existem**: a busca literal por "endogenous transformity" retornou zero; o que existe são duas versões fracas: τ *dinâmica* (Tilley: varia em simulação, é **saída** de contabilidade) [E07, E08, E09] e τ *derivada da estrutura* (Zarbá & Brown: ciclagem muda τ e reordena a hierarquia; método-dependente) [E10, E11, E13, E14].

**Obstáculos documentados que a endogeneidade precisa enfrentar:**
1. **2ª Lei**: se τ variar sem vínculo termodinâmico, há inconsistência [E17]; resposta parcial: equivalência emergy↔exergia se a fronteira incluir ecossistemas [E19]; programa emergy/exergia como medida de organização como candidato a potencial [E20, E21].
2. **Não observabilidade**: "emergy is not an observable state variable" [E04] — logo τ endógena é *por construção*, o que é ao mesmo tempo liberdade e alerta epistemológico.
3. **Disputa de regras**: a própria comunidade dinâmica diverge (Campbell & Lu criticam Tilley [E04, E08]) — a L3 deve **declarar** quais regras assume.
4. **Constância conveniente**: tabelas revisadas periodicamente [E27, E28] e memo de Giampietro: "you cannot do different things using the same graph and using a single given set of fixed transformities" [E24] — o argumento *a favor* da endogeneidade mais forte disponível.

**Como explorar:** a L3 deve (a) fixar o formalismo de Le Corre & Truffet/Campbell & Lu [E14, E15, E04] como base; (b) implementar $B(\tau)$ com regras declaradas; (c) testar $\rho(B+\mathcal D)<1$ em redes reais (sem precedente); (d) comparar formas funcionais (exponencial × potência × racional) — a exponencial é escolha de modelagem, não teorema.

## C4. MPP × MEPP — equivalência só sob igualdade de atividade 𝒜

**A conexão.** O "conflito Odum × Prigogine" não é formal: MPP pergunta qual **projeto/carga** é selecionado quando se extrai trabalho útil; MEP pergunta qual **estado estacionário** maximiza produção total de entropia sob restrições. No regime linear os ótimos diferem por fator fixo ($X_2^\star=\tfrac12 X_2^\sigma$; P01 E-4.4, verificado).

**A ponte e seu limiar:** Dewar deriva MEP por MaxEnt [M13], mas a equivalência entre minimizar a ação e maximizar a dissipação só vale **entre trajetórias de mesma atividade $\mathcal A$** — exatamente o que Grinstein & Linsker demonstraram ao mostrar que a derivação proposta não implica MEP [M42]; Dyke & Kleidon concluem que MEP é inferência, não lei [M15].

**Evidência empírica do desfecho:** a versão fraca de MEP sobrevive em todas as teias testadas; as versões fortes falham em redes multicamada [M09] — o mesmo diagnóstico condicional do MPP. Um preprint persegue explicitamente a reconciliação (MPP × mínima produção de entropia) [M46, X03] — **atenção: preprint não revisado; a formulação do P01 (Teorema 3 + corolário) é anterior e mais precisa**.

**Como explorar:** usar 𝒜 como variável explícita em L2: derivar a condição de falha da equivalência em termos medíveis (Δ𝒜) e mostrar numericamente que o "conflito" desaparece quando 𝒜 é fixada — publicável como nota de esclarecimento conceitual (o campo ainda publica tentativas de reconciliação [M46]).

## Extensões adicionais (não pedidas, de alto valor)

| # | Cruzamento | Gist | Refs |
|---|---|---|---|
| C5 | **TUR × MPP (derivação de C1)** | o trade-off potência × eficiência (C1) pode ser **derivado** da TUR estendida em vez de postulado — atualiza o estatuto de C1 de [C] para teorema sob hipóteses | [T14, T15] |
| C6 | **TUR × C_adapt (C2/Q5)** | limites universais de resposta dão conteúdo físico a $C_{adapt}$ e à expansão em $\sigma^2$ de L1-M2 | [T16, T06] |
| C7 | **Exergia × TUR** | $\dot S_{obs}$ da ENA/exergia é o observável que a TUR usa como denominador — eco-exergia entra como proxy de custo; mas a escolha de β pode inverter a comparação [N06] → sempre reportar com ≥3 tabelas | [N06, N23, T01] |
| C8 | **Ascendência × Pareto (Q6)** | A × overhead de Ulanowicz é o candidato natural à fronteira de Pareto potência × resiliência; a metodologia de fronteira multi-objetivo já existe e é transferível | [M30, M31, T27] |

## Regra de ouro para todos os cruzamentos

> Cada cruzamento acima é **hipótese de pesquisa**, não resultado. Antes de qualquer alegação de novidade: matriz comparativa obrigatória (objeto/hipótese/teoremas/limitações/diferença-real) — em especial para C2 contra Iwasa [N14, N25] e Gingrich–Rotskoff–Horowitz/Bisker [T22, T23], e para C3 contra Tilley [E09].
