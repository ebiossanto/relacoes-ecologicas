# Relações Ecológicas — Sistemas ecológicos como redes adaptativas energéticas

Teoria matemática de **sistemas ecológicos como redes adaptativas
energéticas** — em que a estrutura da rede é parte do estado do sistema —
capaz de prever, sob condições explícitas, quando a auto-organização aumenta
uma potência útil definida sem destruir viabilidade, diversidade e
resiliência.

> **Questão mestra:** sob quais condições uma rede ecológica aberta, sujeita
> a balanços de matéria, energia, manutenção, competição e perturbações,
> desenvolve uma dinâmica adaptativa que aumenta uma potência útil bem
> definida sem destruir viabilidade, diversidade e resiliência?

## Estado atual (18/10/2026 — último commit)

| Item | Status |
|---|---|
| Teoremas 1, 3, 4, 5 + Proposição 2 (MPP em três níveis) | **[T]** demonstrados e verificados numericamente |
| Exemplo da cadeia de 2 níveis (máxima potência em $K/2$) | **[T]** verificado |
| Compêndio de equações (~110, 13 blocos) | **30 verificações, zero falhas** (`P03`) |
| Definição operacional de potência útil $P_{use}^{op}$ (P05) | **Proposta**; verificada em simulação (A5: 0 violações em 4000 passos) |
| Derivação do replicador de balanços + condição de falha do MPP (P06) | **[T]** (B1, B2); verificação B3 com 0 falhas |
| E1 — a fórmula ingênua de $P_{use}$ superestima | **[N]** 0 falhas; superestimativa ~88% em 46 redes reais |
| E5 — reduções agregadas não comutam (Q13) | **[N]** 0 falhas; confirmada neste modelo |
| E2 — saturação em 46 modelos | **[N]** preliminar; sinal fraco, concentrado em poucos modelos |
| E4 — lumpability e $\Delta_{hid}$ em 46 modelos | **[N]** lumpability violada em 45/46; $\Delta_{hid}<0$ em 6/46 |
| E3 — transformidade endógena | **⚠️ sem resultado sustentado** — o arquivo de resultados tem só 2 modelos e contradiz o resumo (ver `artigo-relacoes-ecologicas-rascunho.md` §5.3) |
| OTRA-V (operador adaptativo com restrições) | **Não implementado** — existe só como documento (`otra.md`) |
| L3 (transformidade endógena) e L4 (ORE-F) | **Propostas** — não executadas |
| Q14 (hipóteses de desenvolvimento em séries temporais) | **Não testada** |
| Artigo consolidado | **Rascunho** em preparação (não submetido) |

**Legenda:** **[T]** teorema · **[P]** proposição sob hipóteses ·
**[N]** resultado numérico verificado por execução registrada ·
**[C]** conjectura · **[A]** aberto · **[D]** definição proposta.

## Estrutura do repositório

```
├── P00_PROGRAMA-MESTRE.md        # análise, inventário, glossário, primeiros passos
├── P01_COMPENDIO_EQUACOES.md     # ~110 equações com componentes, contexto e exemplo
├── P02_LINHAS_E_QUESTOES_DE_PESQUISA.md  # Q1–Q18, linhas L1–L6, 27 marcos
├── P03_verificacao_compendio.py  # verificação numérica do compêndio (stdlib, sem dependências)
├── P04_saida_verificacao_compendio.txt   # saída: 30 verificações, 0 falhas
├── P05_DEFINICAO_PUSE_OPERACIONAL.md    # definição de P_use^op + protocolo de medição
├── P06_DERIVACAO_H4.md           # replicador derivado de balanços; condição de falha do MPP
├── 01_formulacao_variacional_MPP.md     # teoremas 1, 3, 4, 5; proposição 2; exemplo; limites
├── 02_verificacao_numerica.py    # verifica T1, P2, T3, Lyapunov Volterra, replicador
├── 03_saida_verificacao.txt      # saída da verificação
├── otra.md                       # crítica ao OTRA + OTRA-V + ruído + Pareto + teorema-alvo
├── Acoplamento não-linear com transformidade endógena em redes tróficas ponderadas.md
├── organistica fisiologica/      # dossiê ORE-F (agregação com balanços preservados)
├── e1_puse.py  e5_q13.py  a5_puse_op.py  b3_replicador.py  lib_rede.py
├── Formalizações matemáticas em *.md   # 8 compêndios de livros (Jørgensen, Odum, Ulanowicz...)
├── docs/
│   ├── research/                 # base bibliográfica: 174 fontes rastreáveis, R01–R04
│   └── ideas/                    # hipóteses HF1–HF5, experimentos E1–E5, roadmap, resultados
├── dados/
│   ├── ecobase/                  # 46 modelos EcoBase parseados + resultados E2/E3/E4/FCI/P_use/A6
│   └── biotime/                  # BioTIME: metadados + dados brutos (não versionados; ~1,46 GB)
├── CONTINUIDADE.md               # snapshot de estado + plano de retomada (ler primeiro)
└── DEVLOG.md                     # histórico cronológico
```

## Como reproduzir

Requer Python 3.13 (stdlib; `02_verificacao_numerica.py` requer
numpy/scipy).

```bash
# Verificação do compêndio: deve dar 30 OK, 0 falhas
python P03_verificacao_compendio.py

# Verificação dos teoremas do MPP
python 02_verificacao_numerica.py

# Experimentos executados (0 falhas cada)
python e1_puse.py
python e5_q13.py
```

Saídas de referência: `P04_saida_verificacao_compendio.txt`,
`03_saida_verificacao.txt`, `docs/ideas/e1_puse_saida.txt`,
`docs/ideas/e5_q13_saida.txt`.

## Resultados principais

1. **O MPP não é um princípio único.** É a composição de acoplamento ótimo
   ($\eta_{MP}\to 1/2$), mínima ação com condição explícita
   ($I=\mathcal A-\tfrac12W$; "mínima ação = máxima produção de entropia"
   só sob $\mathcal A$ constante) e seleção por reinvestimento
   ($\dot{\bar P}=\gamma\,\mathrm{Var}_p(P)\ge0$). Não há contradição
   entre Odum e Prigogine ($X_2^*=\tfrac12X_2^\sigma$).
2. **A fórmula ingênua de potência útil superestima.** Em 46 redes reais,
   $P_{op}/P_{bruta}=0{,}122$ em média; com a definição operacional, $0{,}884$.
3. **O replicador emerge de balanços** — e a seleção maximiza potência
   reprodutivamente convertida ($\eta P/c$), não potência bruta; a condição
   de falha do MPP é exata.
4. **Reduções agregadas não comutam** quando o passo é aproximado (Q13),
   e o macroestado sozinho não prevê a transição sem lumpability forte.
5. **Em dados reais:** lumpability forte violada em 45/46 modelos; FCI
   médio 0,0096; $\Delta_{hid}<0$ em 6/46 modelos.

## Dados

- **EcoBase** (Colleter et al. 2013, 2015): modelos Ecopath with Ecosim
  publicados; cite Colleter et al. **e a referência original de cada modelo
  usado** (campo `reference` nos metadados JSON).
- **BioTIME** (Dornelas et al. 2025): séries temporais de biodiversidade;
  licenças variam por estudo (CC0, CC-BY, ODC-By, ODbL, PDDL). Dados brutos
  não versionados no git (muito grandes) — ver `dados/biotime/README.md`.

## Regras do programa

1. Nenhum resultado numérico é descrito como prova geral.
2. Todo resultado recebe rótulo: teorema / proposição sob hipóteses /
   numérico / conjectura / interpretação / metáfora.
3. Toda equação tem unidades declaradas e o balanço fecha antes da primeira
   simulação.
4. Nenhuma métrica isolada substitui o painel. Reportar fronteiras, não
   escalar.
5. Nenhum baseline é deliberadamente fraco.
6. A IA fica fora da base de confiança. Base de confiança = especificação
   formal + verificadores pequenos + aritmética exata + checadores de
   certificados.
7. Antes de alegar novidade, comparar com a literatura e preencher a matriz
   objeto/hipótese/teoremas/limitações/diferença-real.

## Próximos passos

1. Reexecutar E3 e corrigir as anomalias numéricas de E2/E4.
2. Implementar o OTRA-V (L1-M1) com invariantes verificados.
3. Verificar numericamente as Proposições 1–6 da transformidade endógena
   (L3-M1).
4. Testar Q14 em séries temporais BioTIME.
5. Verificar as referências e as tabelas de $\beta_i$ na fonte primária.
6. Submeter o artigo consolidado (rascunho em preparação).

## Licença

Sem arquivo de licença declarado no repositório até esta data.
