# 05 — Lacunas e pistas

> **Documento 05** · 18/10/2026 · biblio-profundo. IDs → `07-FONTES.md`.

## 1. Lacunas centrais do programa (confirmadas pela literatura)

| # | Lacuna | Origem | O que a literatura diz | Grau de risco |
|---|---|---|---|---|
| L1 | **$P_{use}$ não operacional** — sem definição que separe manutenção, adaptação e dissipação | `otra.md` §3.1, P02 Q1 | Cada teste do MPP operationaliza "potência" à sua maneira (metabolismo [M08], aquisição [M07], empower [M10], descarga [M23]); TUR oferece corrente+dissipação, mas **não** a partição em 4 termos [T01, T23]; Dyke & Kleidon alertam que dissipação ≠ potência útil [M15] | **ALTO** — se Q1 falhar, todo o programa colapsa |
| L2 | **H4 não derivada** (reinvestimento postulado) | P02 Q2 | Nenhum teorema de flutuação deriva dinâmica de seleção [T01, T02]; sem H4 não há princípio [M05]; Lotka e Odum divergem na grandeza maximizada [M01, M20]; reenquadramento testável: H4 = saturação da fronteira de Pareto [T13, T17] | **ALTO** — mas com rota de reenquadramento clara |
| L3 | **β_i não consensuado** | P00 §2.2, L5 | Duas famílias (SWF × C-value) com **resultados e ordenações opostos** [N06, N05]; recálculo canônico precisou de errata [N21]; "não medido, tabelado" [N03, N04] | **ALTO** para L5 — mitigação: ≥3 tabelas + testar o **sinal** |
| L4 | **Lumpability exata é rara** | P02 Q11 | "Exact lumpability of the dynamics is extremely rare" [N15]; estado da arte = limites formais de erro [N16, N28]; Iwasa já tratou agregação perfeita/aproximada em ODEs [N14, N25] | **MÉDIO** — risco de originalidade da L4, não de falsidade |
| L5 | **TUR dá apenas cotas inferiores** — não otimiza nem seleciona | R03 §2 | "Bound ≠ ótimo" demonstrado empírico [T13, T17]; violações com inércia/memória [T09, T30]; longe do equilíbrio a cota cinética domina [T12]; afinidades desconhecidas em campo [T02] | **MÉDIO** — define o que TUR *pode* e o que *não pode* entregar |
| L6 | **Q13 possivelmente inédita** (não-comutatividade $\mathcal R_{C_2}\circ\mathcal R_{C_1}\ne\mathcal R_{C_2\circ C_1}$) | P02 Q13 | Nenhum tratamento direto localizado em lumpability, ENA nem TUR (R04 §4; buscas desta rodada não encontraram contraparte) — **marcação "não verificado por busca incompleta"** | **OPORTUNIDADE** — com dever de casa de matriz comparativa |
| L7 | **Q1/Q3 com protocolos não consensuais** | P02 Q1–Q3 | Fronteira analítica taxa × rendimento **não publicada** (R01 §5) → teorema original possível; DeLong é o teste mais limpo mas de microcosmos [M08] | **ALTO/MÉDIO** — maior ROI potencial do programa |

### Lacunas adicionais relevantes (não listadas no briefing, confirmadas aqui)

| # | Lacuna | Evidência |
|---|---|---|
| L8 | **τ nunca é estado realimentado** — o laço fechado $\tau\to B(\tau)\to W\to C\to B$ não tem precedente localizado | R02 §2; "endogenous transformity" = zero resultados indexados [E09, E10, E04] |
| L9 | **AIC/BIC explícito em avaliação de transformidade não localizado** | R02 §3 (Q15) — ferramentas de incerteza existem [E05, E06, E29] mas comparação preditiva formal, não |
| L10 | **Δ_hid sem aplicação ecológica** — a ferramenta existe (TUR coarse-graining), a aplicação a redes com agregação ENA, não | [T22, T23] × [N29, N30, N31] |
| L11 | **Nenhuma estimativa publicada de $\rho^\star(\sigma)$ ou $\sigma_c^\star$** | R01 §5 (Q5/Q6/Q7) — L1-M4/M5 seriam inéditos |
| L12 | **Lacuna de modelagem dinâmica reconhecida pela própria comunidade emergy (2025)** | [E01] — janela institucional para L3 |

## 2. Low-hanging fruit (custo baixo × risco que reduz)

| # | Pista | Custo | Risco que reduz | Critério de pronto |
|---|---|---|---|---|
| F1 | Adotar provisoriamente $P_{use}=e\,\alpha x_1 x_2$ (modelo de 2 níveis, já verificado) como definição operacional **declarada** e submeter aos 5 contra-exemplos de `otra.md` §3.3 (L2-M1) | 1 semana | L1 (gargalo principal) | definição sobrevive aos 5 contra-exemplos |
| F2 | Derivar H4 **re-enquadrada**: "seleção empurra à fronteira de Pareto TUR"; comparar Q observado vs. bound em 1 rede Ecopath ([G03], [G09]) | 2–3 semanas | L2, L5 | 1 estudo de caso com bound e saturação medidos |
| F3 | Transcrever a tabela β da fonte primária Jørgensen et al. 2005 [N04] (resolve o `[A]` de E-7.4 do P01) | dias | L3 (β) | tabela conferida + faixas do P01 confirmadas ou corrigidas |
| F4 | Rodar E-7.4 com **SWF e C-value** e testar se o resultado qualitativo sobrevive à troca (R04 §, ação 2) | dias | L3 | robustez do sinal verificada |
| F5 | Instalar enaR (GitHub [G01]) e reproduzir FCI/A de 3 redes publicadas (L5-M2 reduzido) | 1 semana | dados/pipeline | 3 redes dentro de tolerância declarada |
| F6 | Baixar 3 modelos do Ecobase [G09] com fronteiras documentadas (início de L5-M1) | 1–2 semanas | dados | metadados de fronteira e unidades conferidos |
| F7 | Montar a **matriz comparativa** da L4 contra os 6 concorrentes ([N14, N25, N13, N15, N16, N27]) + [T22, T23] para Δ_hid | 1 semana | risco de originalidade (L4) | matriz preenchida com "diferença-real" |
| F8 | Verificar a tabela de Jørgensen et al. 2005 **e** a errata de Jørgensen 2015 [N21] antes de calibrar qualquer Ex_eco | dias | L3/L5 | errata incorporada |
| F9 | Atualizar o R03 com as publicações confirmadas (Kwon 2024 [T15]; Tomé & de Oliveira 2025 [T25]) — **feito nesta rodada** | feito | precisão da cadeia de citação | ✔ concluído 18/10/2026 |
| F10 | Arquivar localmente (com hash) qualquer repositório de dados antes de usar — Web of Life já caiu [G10] | contínuo | dependência externa | snapshot versionado |

## 3. Perguntas abertas com maior potencial de originalidade (rank por risco-oportunidade)

1. **Q3** — fronteira analítica "limitado por taxa × limitado por rendimento" em termos medíveis (nenhuma publicação localizada).
2. **Q13** — não-comutatividade de rotas de agregação (busca negativa replicada em 2 rodadas).
3. **Q12/Δ_hid** — certificado de irreversibilidade oculta com dados ENA reais (ferramenta pronta, lacuna de aplicação).
4. **Q15** — AIC/BIC para $K\ne0$ vs linear em emergy (lacuna metodológica reconhecida).
5. **Q8** — fechar o laço τ endógeno com regras de contabilidade declaradas (janela institucional [E01]).
6. **Q5/Q7** — expansão em $\sigma^2$ e $\sigma_c^\star$ (sem literatura; L1-M4/M5 inéditos).
