# 06 — Roadmap Rápido (4 semanas)

Ordem por impacto ÷ esforço, com dependências e mapeamento aos marcos do programa (`P02`).

## Ordem de execução

| Semana | Dia | Experimento | Status | Entregável | Dependência | Marco P02 |
|--------|-----|-------------|--------|------------|-------------|-----------|
| 1 | 1–2 | **E5** (Q13) | ✅ CONCLUÍDO | `e5_q13.py` + `docs/ideas/e5_q13_saida.txt`: d(R1)=0, d(R2)>0, Q13 confirmada | Nenhuma | L2-M1 (validação) |
| 1 | 3–5 | **E1** (P_use) | ✅ CONCLUÍDO | `e1_puse.py` + `docs/ideas/e1_puse_saida.txt`: FCI=0.230769, α*=1,333333, contrarrequisitos + superestimativa quantificados | Nenhuma | L2-M1, L4-M1 |
| 2 | 6–7 | `lib_rede.py` | ⏳ próximo | Biblioteca compartilhada (matriz, power iteration, lump, simulate) | E5, E1 | — |
| 2 | 8–10 | **E3** (τ endógena) | ⏳ | `e3_tau.py` + relatório: τ*, ρ(B+D), comparação de 3 formas | lib_rede | L2-M1, L4-M1 |
| 3 | 11–13 | **E2** (saturação S) | ⏳ | `e2_saturacao.py` + relatório: ρ_spearman(S, biomassa), S por guilda | lib_rede, EN16 | L2-M1 (validação com dados reais) |
| 3 | 14–15 | **E4** (lumpability) | ⏳ | `e4_lump.py` + relatório: ΔHid por nível, controles | lib_rede, EN09/EN10 | L3-M1 (H5) |
| 4 | 16–17 | Consolidação | ⏳ | `08-SINTESE` atualizado com resultados E1–E5 | Todos | — |
| 4 | 18–20 | Buffer | ⏳ | Refinamentos: E2 estendido (I_F, CX-4), E4 estendido (autopoiese, CX-5) | — | — |

> **Marcos atingidos (atualizado 18/10/2026):**
> - **L2-M1 (validação numérica do MPP):** E1 e E5 executados, 0 falhas, regressão vs P04 em ambos. **Avançado.**
> - **L4-M1 (H1: potência máxima):** limite de P_use quantificado (contrarrequisitos + superestimativa). **Avançado.**
> - **Q13 (não-comutatividade):** confirmada neste modelo (E5). **Concluída.**
> - **Q1 / P_use (gargalo L2-M1):** lacuna reafirmada com números — P_use ingênua superestima; precisa de restrições (OTRA-V §9B).

> **Correções de honestidade aplicadas (18/10/2026):** o pseudocódigo de `07-SUGESTOES_PARA_IMPLEMENTACAO.md` foi marcado como obsoleto (referenciava matriz 8×8 inexistente no P04 e critério `R>1` logicamente impossível). Fonte da verdade: `e5_q13.py`, `e1_puse.py`, `08-RESULTADOS_E1_E5.md`.

## Dependências (grafo)

```
E5 ──┐
E1 ──┴─→ lib_rede ──┬─→ E3 ──→ E2
                    └─→ E4
```

- **E5 e E1** são independentes e podem rodar em paralelo (2 pessoas ou 2 dias sequenciais).
- **lib_rede** é prerequisite de E2/E3/E4 (parser ENA, power iteration, lump).
- **E3** precede **E2** porque S usa τ endógena (E-9.6) para calibrar σ.
- **E4** depende de lib_rede mas não de E3 (pode rodar em paralelo com E2).

## Marcos atingidos

| Marco P02 | Critério | Experimento que o atinge |
|-----------|----------|--------------------------|
| L2-M1 (validação numérica do MPP) | 30 verificações + E5 (Q13) + E1 (P_use) | E5, E1 |
| L4-M1 (H1: potência máxima) | E1 (saturação de P_use) | E1 |
| L3-M1 (H5: separação de escalas) | E4 (ΔHid em agregações) | E4 |

## Riscos e mitigação

| Risco | Probabilidade | Mitigação |
|-------|--------------|-----------|
| EN16 não baixa (Web of Life offline) | Alta | Usar EN09 (anel 25) + EN10 como fallback; arquivar com hash (F10). |
| Picard diverge em E3 | Média | Testar 3 formas funcionais; se todas divergirem, o resultado é "não há ponto fixo" (refutação legítima). |
| Markovização (k = f/x) inválida em EN16 | Média | Rotular como [N]; usar apenas biomassa relativa (E-8.4). |
| ΔHid < 0 em E4 | Baixa | Bug no código (controle exato–exato); usar P04 como regressão. |

## Critério de sucesso do roadmap

| Métrica | Alvo |
|---------|------|
| Lacunas preenchidas (05-LACUNAS) | ≥ 6/12 |
| Hipóteses com resultado numérico | 5/5 (HF1–HF5) |
| Experimentos com regressão vs P04 | E1, E5 (obrigatório) |
| Tempo total | ≤ 20 dias úteis |
