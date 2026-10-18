# CONTINUIDADE — Documento de Continuidade

> **Projeto:** Relações Ecológicas — programa de pesquisa em ecologia teórica
> **Local:** `D:\Biblioteca\Relações ecologicas`
> **Última atualização:** 18/10/2026
> **Documento vivo:** este arquivo é o **snapshot de estado** + **plano de retomada**. Atualize-o a cada passo (mesmo commit do `DEVLOG.md`). É o primeiro arquivo a ler ao retomar o trabalho.

---

## 1. Estado atual (snapshot)

### O que está feito
- **Corpus organizado** (`P00`–`P04`): inventário, ~110 equações verificadas, 18 questões (Q1–Q18), 6 linhas (L1–L6), 27 marcos.
- **Pesquisa bibliográfica:** `docs/research/` com 9 arquivos oficiais + 4 relatórios (R01–R04), 174 fontes rastreáveis.
- **Ideação:** `docs/ideas/` com 8 arquivos (5 hipóteses HF1–HF5, 5 experimentos E1–E5, 10 conexões inéditas, roadmap de 4 semanas).
- **Experimentos executados (semana 1):**
  - `e5_q13.py` → 0 falhas — Q13 confirmada neste modelo.
  - `e1_puse.py` → 0 falhas — P_use ingênua superestima; contrarrequisitos quantificados.
- **Repositório git** inicializado (commit baseline `5210753`) e **publicado no GitHub**: https://github.com/ebiossanto/relacoes-ecologicas (privado, branch master).
- **Agentes de pesquisa** (`biblio-profundo`, `fome-ideador`) criados e registrados em `~/.config/opencode/opencode.json`.

### O que falta (próxima semana do roadmap)
- `lib_rede.py` (biblioteca compartilhada: matriz, power iteration, lump, simulate, parser ENA).
- **E3** — τ endógena (ponto fixo, ρ(B+D), comparação de 3 formas funcionais).
- **E2** — índice de saturação S em malha empírica (OTTO×EN) — depende de EN16/EN10.
- **E4** — ΔHid em pares fina×agregada (ENA).
- Consolidação (semana 4): atualizar `08-SINTESE` com resultados E1–E5.
- Decisões pendentes: apagar `mpp_odum (1).zip` (duplicata); instalar numpy/scipy (opcional).

### Bloqueios conhecidos
- `websearch` (opencode) ficou indisponível em várias rodadas (erro 401) — usar Crossref/OpenAlex/Semantic Scholar via `webfetch`.
- `EN16` (OTTO 422 espécies) pode estar offline (Web of Life) — fallback: EN09 (anel 25) + EN10.
- Tabelas de `β_i` (eco-exergia) e referências de `01_formulacao_variacional_MPP.md` estão marcadas como "a conferir" na fonte primária — verificar antes de calibrar.

---

## 2. Próximos passos imediatos (ordem por impacto÷esforço)

1. **Criar `lib_rede.py`** — parser ENA (CSV sem scipy), `mult(A,x)`, `power_iter`, `simulate`, `lump(A,groups)` (reutilizar o `lump_medio` validado em E5). Dependência de E2/E3/E4.
2. **Implementar E3** (`e3_tau.py`) — iteração de Picard com `η_i(τ)=η₀·exp(−τ·λ_i)`, `λ` via power iteration; ρ(B+D) por diferenças finitas; comparação exponencial × potência × racional.
3. **Implementar E4** (`e4_lump.py`) — ΔHid em pares fina×agregada; reutiliza `lump_medio` de E5.
4. **Implementar E2** (`e2_saturacao.py`) — só após obter EN16/EN10; fallback EN09.
5. **Consolidação** — atualizar `docs/ideas/08-SINTESE` e `P00` com resultados.

---

## 3. Como retomar (checklist para a próxima sessão)

1. Ler este arquivo (`CONTINUIDADE.md`) e `DEVLOG.md` (últimas 3 entradas).
2. Verificar `git status` e `git log --oneline -5`.
3. Rodar regressão antes de qualquer resultado novo:
   ```powershell
   cd "D:\Biblioteca\Relações ecologicas"
   python P03_verificacao_compendio.py        # deve dar 30 OK, 0 falhas
   python e5_q13.py                          # 0 falhas
   python e1_puse.py                          # 0 falhas
   ```
4. Conferir que `P04_saida_verificacao_compendio.txt` e as saídas em `docs/ideas/` existem.
5. Iniciar pelo próximo passo da §2 (lib_rede.py).
6. Ao concluir um passo: atualizar `DEVLOG.md` (nova entrada) e este arquivo (snapshot + próximos passos).

---

## 4. Mapa de arquivos-chave

| Arquivo | Papel |
|---------|-------|
| `P00_PROGRAMA-MESTRE.md` | Análise do corpus, inventário, glossário, primeiros passos |
| `P01_COMPENDIO_EQUACOES.md` | ~110 equações (componentes, contexto, exemplo) — fonte canônica |
| `P02_LINHAS_E_QUESTOES_DE_PESQUISA.md` | Q1–Q18, L1–L6, 27 marcos, gargalos |
| `P03_verificacao_compendio.py` | Verificação numérica (30 checks, 0 falhas, stdlib) |
| `P04_saida_verificacao_compendio.txt` | Saída canônica da verificação |
| `e1_puse.py` / `e5_q13.py` | Experimentos executados (semana 1) |
| `docs/research/00–08` | Base bibliográfica consolidada (174 fontes) |
| `docs/ideas/00–08` | Hipóteses, experimentos, roadmap, resultados E1/E5 |
| `docs/ideas/06-ROADMAP_RAPIDO.md` | Roadmap de 4 semanas (status atualizado) |
| `docs/ideas/07-SUGESTOES_PARA_IMPLEMENTACAO.md` | **Obsoleto** (marcado) — não usar como fonte |
| `otra.md` | OTRA-V, funcional 𝒥, ruído, Pareto, teorema-alvo; contrarrequisitos §3.3 |
| `Acoplamento não-linear com transformidade endógena...md` | Tensor K, Proposições 1–6 (base L3) |
| `organistica fisiologica/` | Dossiê ORE-F (base L4) |
| `DEVLOG.md` | Histórico cronológico (append-only) |
| `CONTINUIDADE.md` | Este arquivo — snapshot + retomada |

---

## 5. Decisões em aberto

1. **Apagar `mpp_odum (1).zip`** (duplicata exata de `mpp_odum.zip`) — confirmar com o usuário.
2. **Instalar numpy/scipy?** Atualmente não instalados; experimentos são stdlib. Decisão adiada (impacta E2/E3 se precisarem de álgebra linear densa).
3. **Tabelas de `β_i` (eco-exergia):** abrir Jørgensen et al. 2005 (A3) e transcrever a tabela antes de calibrar L5.
4. **Sublinha de indecidibilidade algorítmica (Gödel/Turing):** excluída do programa (E5 confirmou por redução direta; E2/E3 refutaram o proxy de Kolmogorov). Não reabrir sem nova evidência.

---

## 6. Riscos e mitigação (atualizado)

| Risco | Prob. | Mitigação |
|-------|-------|-----------|
| EN16 (OTTO) offline | Alta | Fallback EN09 (anel 25) + EN10; arquivar com hash (F10) |
| Picard diverge em E3 | Média | Testar 3 formas funcionais; refutação legítima se todas divergirem |
| Markovização (k=f/x) inválida em EN16 | Média | Rotular como [N]; usar apenas biomassa relativa (E-8.4) |
| ΔHid < 0 em E4 | Baixa | Bug no código (controle exato–exato); usar P04 como regressão |
| `websearch` indisponível | Alta | Crossref/OpenAlex/Semantic Scholar via `webfetch` |
| Invenções em subagentes | Média | Sempre executar e verificar numericamente antes de citar |

---

## 7. Histórico de handoffs (append-only)

### 18/10/2026 · agente principal · Todos os experimentos executados
- E2: Spearman = -0,43 (S cai com biomassa), S(consumidor) < S(produtor) (previsão confirmada).
- E3: 44/46 modelos, racional converge em ~8/10, exponencial/potência estáveis em 9/10.
- E4: 46/46 modelos, lumpability violada em 45/46, ΔHid < 0 em 6/46.
- B3: 0 falhas. P06 criado. L2-M2 avançado.
- BioTIME: metadados + raw data baixados.
- Próximo: B6 (extensão P03), C1-C4 (fronteira de validade), dados terrestres.
- Código: `b3_replicador.py` (0 falhas). P06 criado (P06_DERIVACAO_H4.md).
- Teorema B1: homogeneidade -> Teorema 5 recuperado.
- Teorema B2: condicao de falha do MPP demonstrada com contraexemplo numerico.
- L2-M2: avançado (B1-B5 concluídos; B6 pendente).
- Próximo: B6 (extender P03) ou C1-C4 (fronteira de validade). E3/E4 completo. E2 (saturação). Dados terrestres.
- Metadados (2,43 MB) + raw data (183,75 MB ZIP / 1,46 GB CSV, ~12M registros).
- Documentação: `dados/biotime/README.md`.
- Raw data não versionado no git (muito grande) — documentado como baixável.
- Próximo: E2 (saturação S) com EN09/EN10 ou dados BioTIME. Dados terrestres (Kluane) pendente.
- E4: `dados/ecobase/e4_lump.py` + resultados. 45 modelos, lumpability violada em 44/45, ΔHid < 0 em 6/45, d_traj médio = 0,715.
- E3: `dados/ecobase/e3_tau.py` + resultados (10 modelos). Racional converge em 8/10; exponencial/potência estáveis em 9/10 (ρ<1); 1 modelo instável.
- Próximo: E2 (saturação S) — depende de EN16/EN10; fallback EN09. Dados terrestres e séries temporais (Kluane, BioTIME, LTER).
- Código: `dados/ecobase/a6_protocolo.py` + saída `dados/ecobase/a6_protocolo.csv`.
- Resultado: 46 modelos processados, 6 fluxos indispensáveis identificados, protocolo consistente.
- Razão P_op/P_bruta média = 0,884 (superestimativa ~11,6% nos dados reais).
- L2-M1: praticamente concluído (definição proposta + verificação + protocolo validado em dados reais).
- Próximo: Fase B (derivação de H4, L2-M2) ou E3 (τ endógena).
- 46 modelos EcoBase coletados e parseados (1590 grupos, 14826 entradas de dieta).
- Resultados preliminares: FCI médio = 0,0096; P_op/P_bruta médio = 0,122 (superestimativa ~87,8%).
- Scripts: parse_ecobase.py, catalogo_ecobase.py, demo_fci.py, batch_fci.py, batch_puse.py.
- Próximo: usar dados para validar P_use^op (A6) em redes reais.
- Código: `a5_puse_op.py` + saída `docs/ideas/a5_puse_op_saida.txt`.
- Resultado: 0 violações em 4000 passos (4 params). Fórmula ingênua viola sistematicamente.
- L2-M1: avançado (P05 proposta + A5 verificado; falta protocolo A6).
- Próximo passo: A6 (validar protocolo de medição com dados simulados).
- Documento: `P05_DEFINICAO_PUSE_OPERACIONAL.md` (definição operacional com restrições, funcional completo, protocolo de medição).
- A4 marcado concluído no `L2_PLANO_DESENVOLVIMENTO.md`; próximo passo A5 (verificação numérica dos 5 contrarrequisitos, ≥ 3 parametrizações).
- Marcos: L2-M1 avançado (definição proposta; falta verificação).
- Linha ativa: **L2 — Fundamentos** (mais promissora, fundação de todas as demais).
- Plano de desenvolvimento: `L2_PLANO_DESENVOLVIMENTO.md` (objetivo, marcos, to-do A–D, próximo passo A4).
- Próximo passo: **A4** — definição formal de $P_{use}^{op}$ com restrições (cone tangente + simplex + balanço de energia), derivada de `otra.md` §9B. Estimativa 3–5 dias.
- Marcos atingidos: E1 e E5 (0 falhas). L2-M1 avançado (falta definição com restrições).
- Repositório privado criado: https://github.com/ebiossanto/relacoes-ecologicas (branch master).
- Commit baseline `5210753` publicado; working tree limpo.
- Próximo passo inalterado: `lib_rede.py` (semana 2 do roadmap).
- Entregue: P00–P04, pesquisa bibliográfica (R01–R04, docs/research/), ideação (docs/ideas/), E1 e E5 executados (0 falhas), correções de honestidade, repositório git inicializado, DEVLOG.md e CONTINUIDADE.md.
- Próximo passo: `lib_rede.py` (semana 2 do roadmap).
- Arquivos de referência para retomada: este arquivo (§2) + `DEVLOG.md` (últimas entradas) + `docs/ideas/06-ROADMAP_RAPIDO.md`.
