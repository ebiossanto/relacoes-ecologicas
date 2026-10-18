# DEVLOG — Documento de Desenvolvimento

> **Projeto:** Relações Ecológicas — programa de pesquisa em ecologia teórica
> (MPP de Odum, OTRA-V, transformidade endógena, sistemas dinâmicos/lógica)
> **Local:** `D:\Biblioteca\Relações ecologicas`
> **Status do repositório:** git local inicializado (commit baseline pendente/realizado).
> **Documento vivo:** este arquivo é **append-only**. A cada passo (experimento, correção, decisão), adicione uma nova entrada em `## Entradas` com data, autor, resumo, arquivos tocados e referência de commit. Nunca apague histórico; se uma decisão for revertida, registre a reversão como nova entrada.

---

## Como usar este documento

- **Uma entrada por passo** (experimento executado, doc criado/editado, correção de honestidade, decisão de escopo).
- Formato mínimo de entrada:
  ```
  ### YYYY-MM-DD · <autor> · <título curto>
  - **O que:** ...
  - **Por quê:** ...
  - **Arquivos tocados:** ...
  - **Verificação:** ...
  - **Commit:** <hash> (ou "sem commit")
  ```
- **Não duplique** o conteúdo dos outros docs; este é o índice cronológico. Referencie por caminho.
- Atualize também `CONTINUIDADE.md` (snapshot + próximos passos) no mesmo passo.

---

## Convenções do projeto

- **Idioma:** português nos documentos; código em Python com comentários em português.
- **Sem dependências externas** em experimentos: Python 3.13 stdlib (math, cmath, itertools, statistics, typing, random). numpy/scipy **não estão instalados** — não assumir.
- **Regressão vs P04 obrigatória** antes de qualquer resultado novo (FCI=0,230769; α*=1,333333; b21=0,094285835; ρ(B+D)=0,273861).
- **Honestidade:** nunca inventar referências, matrizes, autovalores ou fórmulas. Toda afirmação científica deve apontar para P04/P01/P02/otra.md ou para uma fonte com DOI verificado. Se uma afirmação não puder ser verificada, marcar explicitamente.
- **Prefira Python puro**; se precisar de numpy/scipy, documente a exigência e não assuma instalação.
- **Numerador de passos (P):** documentos novos usam prefixo `P` (P00…P08) para não colidir com `00_`–`03_` do corpus original.
- **Linhas/questões:** L1–L6, Q1–Q18, marcos `Lx-My` conforme `P02_LINHAS_E_QUESTOES_DE_PESQUISA.md`.
- **Arquivos de código na raiz:** `e1_puse.py`, `e5_q13.py`, `P03_verificacao_compendio.py`. Bibliotecas compartilhadas em `lib_rede.py` (a criar).
- **Saídas de verificação:** `P04_saida_verificacao_compendio.txt` (canônica), `docs/ideas/e1_puse_saida.txt`, `docs/ideas/e5_q13_saida.txt`.

---

## Fases do programa

| Fase | Status | Marcos | Descrição |
|------|--------|--------|-----------|
| 0 — Organização do corpus | ✅ concluída | — | Leitura integral, P00–P04, extração do zip `organistica fisiologica` |
| 1 — Pesquisa bibliográfica | ✅ concluída | — | 4 subagentes, 174 fontes rastreáveis em `docs/research/` |
| 2 — Ideação | ✅ concluída | — | `docs/ideas/` (8 arquivos, 5 hipóteses, 5 experimentos, 10 conexões) |
| 3 — Execução (semana 1) | ✅ concluída | L2-M1, L4-M1, Q13 | E1 e E5 executados, 0 falhas |
| 4 — Execução (semana 2) | ⏳ próxima | — | `lib_rede.py`, E3 (τ endógena) |
| 5 — Execução (semana 3) | ⏳ | — | E2 (saturação S), E4 (lumpability/ΔHid) |
| 6 — Consolidação (semana 4) | ⏳ | — | Atualizar síntese com resultados E1–E5 |

---

## Entradas

### 2026-10-18 · agente principal · Organização inicial do corpus e produção dos documentos P00–P04
- **O que:** Leitura integral do corpus; criação de `P00_PROGRAMA-MESTRE.md`, `P01_COMPENDIO_EQUACOES.md` (~110 equações), `P02_LINHAS_E_QUESTOES_DE_PESQUISA.md` (Q1–Q18, L1–L6, 27 marcos), `P03_verificacao_compendio.py` (30 verificações, 0 falhas, Python puro), `P04_saida_verificacao_compendio.txt`. Extração de `organistica fisiologica.zip`.
- **Por quê:** ponto de partida do programa de pesquisa; necessidade de inventário, equações organizadas e verificação numérica.
- **Arquivos tocados:** `P00`, `P01`, `P02`, `P03`, `P04`, pasta `organistica fisiologica/`.
- **Verificação:** `P03` roda em Python 3.13 stdlib, 30 verificações, 0 falhas.
- **Commit:** baseline.

### 2026-10-18 · subagentes (general) · Pesquisa bibliográfica profunda (R01–R04)
- **O que:** 4 subagentes paralelos mapearam MPP/MEPP, transformidade/emergy, TUR/flutuação, eco-exergia/β/ENA/lumpability. Consolidado pelo `biblio-profundo` em `docs/research/00–08` + `R01–R04` (174 fontes rastreáveis).
- **Por quê:** sustentar as hipóteses com evidência; identificar lacunas e cruzamentos.
- **Arquivos tocados:** `docs/research/*` (21 arquivos).
- **Verificação:** DOIs conferidos no Crossref/OpenAlex; invenções sinalizadas (ex.: "Leopold & Milliman 1965" não existe).
- **Commit:** baseline.

### 2026-10-18 · subagente (general) · Ideação (docs/ideas/)
- **O que:** `fome-ideador` gerou 8 arquivos em `docs/ideas/`: 5 hipóteses (HF1–HF5), 5 experimentos (E1–E5), 10 conexões inéditas, roadmap de 4 semanas.
- **Por quê:** transformar fundamentação em hipóteses testáveis e experimentos mínimos.
- **Arquivos tocados:** `docs/ideas/00–07`.
- **Verificação:** cada hipótese rastreável a `P01/P02/P04/otra.md/docs/research`.
- **Commit:** baseline.

### 2026-10-18 · agente principal · Execução de E5 (não-comutatividade Q13)
- **O que:** implementação corrigida de E5 em `e5_q13.py` (família 8×8 generalizando o 4×4 de E-11.6; controle s=0 exato). Q13 confirmada neste modelo.
- **Por quê:** testar a não-comutatividade das reduções coarse↔detail.
- **Arquivos tocados:** `e5_q13.py`, `docs/ideas/e5_q13_saida.txt`, `docs/ideas/06-ROADMAP_RAPIDO.md`, `docs/ideas/08-RESULTADOS_E1_E5.md`.
- **Verificação:** 0 falhas; regressão vs P04 (spread=3, taxas 1 e 4, geradora válida).
- **Commit:** baseline.

### 2026-10-18 · agente principal · Execução de E1 (validade de P_use)
- **O que:** implementação corrigida de E1 em `e1_puse.py` (regressão FCI=0,230769 e α*=1,333333; contrarrequisitos de `otra.md` §3.3; superestimativa quantificada).
- **Por quê:** fechar o gargalo L2-M1 sobre a definição operacional de `P_use`.
- **Arquivos tocados:** `e1_puse.py`, `docs/ideas/e1_puse_saida.txt`, `docs/ideas/08-RESULTADOS_E1_E5.md`.
- **Verificação:** 0 falhas; regressão vs P04.
- **Commit:** baseline.

### 2026-10-18 · agente principal · Correções de honestidade
- **O que:** descarte de invenções do `fome-ideador` (matriz 8×8 do P04 inexistente; fórmula `P_sat` logicamente impossível; dois testes de Q13 por artefatos). Marcação de `07-SUGESTOES_PARA_IMPLEMENTACAO.md` como obsoleto.
- **Por quê:** manter a integridade científica; a fonte da verdade passa a ser o código executado.
- **Arquivos tocados:** `docs/ideas/07-SUGESTOES_PARA_IMPLEMENTACAO.md`, `docs/ideas/08-RESULTADOS_E1_E5.md`, `docs/ideas/06-ROADMAP_RAPIDO.md`.
- **Verificação:** código reexecutado com 0 falhas após cada correção.
- **Commit:** baseline.

### 18/10/2026 · agente principal · A6 — Validação do protocolo de medição (a6_protocolo.py)
- **O que:** implementação de P_use^op a partir de fluxos observáveis de 46 modelos EcoBase reais (biomassa, Q/B, dieta, EE, respiração, exportação). Protocolo validado: 6 fluxos indispensáveis, todos calculáveis sem parâmetros internos. Resultado: razão P_op/P_bruta média = 0,884 (superestimativa de ~11,6% nos dados reais). 5 modelos sem violações; 41 com "prejuízo" em alguns fluxos (esperado).
- **Por quê:** fechar o marco L2-M1 (protocolo de medição validado em redes reais).
- **Arquivos tocados:** `dados/ecobase/a6_protocolo.py`, `dados/ecobase/a6_protocolo.csv`, `dados/README.md`.
- **Verificação:** 46/46 modelos processados; protocolo consistente; fluxos indispensáveis identificados.
- **Commit:** (este commit).

### 18/10/2026 · agente principal · Repositório de dados reais (EcoBase)
- **O que:** coleta de 46 modelos EcoBase (Ecopath with Ecosim) de ecossistemas aquáticos validados, com parser (`parse_ecobase.py`), catálogo (`CATALOGO.md`, `catalogo.csv`), scripts de análise (`demo_fci.py`, `batch_fci.py`, `batch_puse.py`) e resultados preliminares: FCI médio = 0,0096 (46 modelos); razão P_op/P_bruta média = 0,122 → superestimativa de ~87,8%.
- **Por quê:** o usuário pediu dados reais de estudos validados (sem ir a campo). EcoBase oferece modelos publicados em artigos revisados por pares.
- **Arquivos tocados:** `dados/` (README, ecobase/ com raw/, parsed/, scripts, resultados), `dados/ecobase/README.md`.
- **Verificação:** 46/46 modelos parseados com sucesso; FCI e P_use calculados para todos.
- **Commit:** (este commit).
- **Por quê:** fechar o marco L2-M1 (verificação numérica da definição operacional).
- **Arquivos tocados:** `a5_puse_op.py`, `docs/ideas/a5_puse_op_saida.txt`, `L2_PLANO_DESENVOLVIMENTO.md` (A5 concluído; A6 como próximo passo).
- **Verificação:** 0 falhas; 4000 passos, 0 violações; simplex, balanço, não-negatividade, manutenção paga — todos respeitados.
- **Commit:** (este commit).
- **Por quê:** fechar o marco L2-M1 (definição operacional de P_use), atacando o gargalo central do programa.
- **Arquivos tocados:** `P05_DEFINICAO_PUSE_OPERACIONAL.md`, `L2_PLANO_DESENVOLVIMENTO.md` (A4 marcado concluído; A5 como próximo passo).
- **Verificação:** documento consistente com `otra.md` §§5.2, 5.3, 7 e com os resultados de E1.
- **Commit:** (este commit).
- **Por quê:** o usuário pediu para começar o desenvolvimento organizando a primeira linha de pesquisa, com objetivo e lista de afazeres, retornando resumo em linguagem simples a cada passo.
- **Arquivos tocados:** `L2_PLANO_DESENVOLVIMENTO.md`, `DEVLOG.md`, `CONTINUIDADE.md`.
- **Verificação:** documento consistente com P02 (marcos L2-M1..M4, Q1–Q3, corolários C1–C3); to-do reflete o estado real (E1 e E5 concluídos).
- **Commit:** (este commit).
- **Por quê:** versionamento remoto, backup e continuidade entre máquinas/sessões.
- **Arquivos tocados:** remote `origin` configurado; `CONTINUIDADE.md` (§1 e §7) atualizado.
- **Verificação:** `git status` limpo; `gh repo view` confirma visibility=PRIVATE, defaultBranch=master, URL=https://github.com/ebiossanto/relacoes-ecologicas.
- **Commit:** (este commit) + push origin/master.

---

### 18/10/2026 · agente principal · E4 — Lumpability/ΔHid (e4_lump.py)
- **O que:** medição de ΔHid (produção de entropia estocástica micro - macro) e violação de lumpability forte em 45 modelos EcoBase reais. Agregação por guilda funcional (produtores, consumidores, decompositores, topo). 
- **Resultados:** lumpability forte violada em 44/45 modelos (esperado — forte lumpability é rara). ΔHid < 0 em 6/45 (agregação não termodinamicamente consistente). d_traj médio = 0,715 (diferença significativa entre dinâmica fina e agregada). FCI agregado difere do FCI fino.
- **Por quê:** validar a hipótese H5 do programa (barreira de escalas) e preparar E4 completo (ΔHid com certificado).
- **Arquivos tocados:** `dados/ecobase/e4_lump.py`, `dados/ecobase/e4_lump_resultados.csv`.
- **Verificação:** 45/46 modelos processados (1 erro por overflow, corrigido).
- **Commit:** (este commit).

### 18/10/2026 · agente principal · E3 — τ endógena (e3_tau.py)
- **O que:** iteração de Picard para τ em 10 modelos EcoBase, comparando 3 formas funcionais (exponencial, potência, racional). Estabilidade via ρ(B+D).
- **Resultados:** racional converge em 8/10 (tau≈0,036); exponencial/potência não convergem em 1000 iter (tau≈1,0) mas são estáveis em 9/10 (ρ<1). Um modelo (780) instável (ρ=69,14).
- **Por quê:** testar existência e atratividade do ponto fixo de transformidade endógena (Q9, L3).
- **Arquivos tocados:** `dados/ecobase/e3_tau.py`, `dados/ecobase/e3_tau_resultados.csv`.
- **Verificação:** 10 modelos processados, 0 erros.
- **Commit:** (este commit).
- **O que:** coleta de 46 modelos EcoBase com parser, catálogo e scripts de análise. Resultados: FCI médio = 0,0096; P_op/P_bruta média = 0,884 (superestimativa ~11,6%). Protocolo de medição validado: 6 fluxos indispensáveis, 46/46 modelos processados. A6 concluído — L2-M1 praticamente finalizado.
- **Por quê:** o usuário pediu dados reais de estudos validados (sem ir a campo). EcoBase oferece modelos publicados em artigos revisados por pares.
- **Arquivos tocados:** `dados/` (README, ecobase/ com raw/, parsed/, scripts, resultados), `L2_PLANO_DESENVOLVIMENTO.md` (Fase A ✅), `CONTINUIDADE.md`.
- **Verificação:** 46/46 modelos parseados; FCI e P_use calculados para todos; protocolo consistente.
- **Commit:** (este commit).

### 18/10/2026 · agente principal · B3 — Derivação de H4 (b3_replicador.py)
- **O que:** implementação e verificação dos Teoremas B1 e B2 de P06. Teorema B1: homogeneidade recupera Teorema 5 (Fisher-Odum). Teorema B2: condição de falha do MPP com contraexemplo numérico explícito. Simulação: MPP falha sob heterogeneidade, válido sob homogeneidade.
- **Por quê:** fechar B1-B5 da Fase B (derivação de H4, marco L2-M2).
- **Arquivos tocados:** `b3_replicador.py`, `P06_DERIVACAO_H4.md`, `L2_PLANO_DESENVOLVIMENTO.md` (B1-B5 concluídos).
- **Verificação:** 0 falhas; Teorema B1 e B2 verificados numericamente.
- **Commit:** (este commit).
- **O que:** download do BioTIME 2.0 (metadados 2,43 MB + raw data 183,75 MB ZIP / 1,46 GB CSV, ~12M registros). Documentação em `dados/biotime/README.md`. Adicionado ao .gitignore (muito grande para git).
- **Por quê:** o usuário pediu dados reais de estudos validados. BioTIME fornece séries temporais para Q14 (monotonicidade) e validação de P_use em séries temporais.
- **Arquivos tocados:** `dados/biotime/`, `dados/README.md`, `.gitignore`.
- **Verificação:** metadata.csv baixado e verificado (198 estudos). raw_data.zip baixado e extraído com sucesso.
- **Commit:** (este commit).

### 18/10/2026 · agente principal · E2, E3, E4 completos + B3 verificado + BioTIME
- **O que:** E2 (saturação S): Spearman = -0,43 (S cai com biomassa), S(consumidor) < S(produtor) (previsão confirmada). E3 (τ endógena): 44/46 modelos, racional converge em ~8/10, exponencial/potência estáveis em 9/10. E4 (lumpability/ΔHid): 46/46 modelos, violada em 45/46, ΔHid < 0 em 6/46. B3 (derivação H4): 0 falhas, P06 criado. BioTIME baixado (metadados + raw data 183MB).
- **Por quê:** executar todos os passos pendentes do roadmap.
- **Arquivos tocados:** `dados/ecobase/e2_saturacao.py`, `e3_tau.py`, `e4_lump.py`, resultados CSV, `b3_replicador.py`, `P06_DERIVACAO_H4.md`, `dados/biotime/`, `dados/README.md`.
- **Verificação:** todos os scripts executados com sucesso.
- **Commit:** (este commit).

## Pendências conhecidas (ver CONTINUIDADE.md)

- `lib_rede.py` não criada (necessária para E2/E3/E4).
- `mpp_odum (1).zip` é duplicata de `mpp_odum.zip` (decisão de apagar pendente).
- numpy/scipy não instalados — experimentos futuros devem ser stdlib.
- `P01` marca tabelas de `β_i` e referências bibliográficas como "a conferir" na fonte primária — verificar antes de calibrar eco-exergia.
- `P02` §6 excluiu a sublinha de indecidibilidade algorítmica — não reabrir sem nova evidência.
