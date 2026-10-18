# P06 — Derivação de H4: replicador a partir de balanços energéticos

> **Documento P06** · versão 1.0 · 18/10/2026
> **Linha:** L2 — Fundamentos (marco **L2-M2**)
> **Status:** proposição (a verificar numericamente — tarefa B6)
> **Fontes:** `otra.md` §7 (derivação da hipótese de reinvestimento); `P01` E-5.5 (potência do nível 2); `P02` Q2; `01_formulacao_variacional_MPP.md` (Teorema 5 Fisher–Odum).

---

## 1. Motivação

O documento `01_formulacao_variacional_MPP.md` contém três teoremas verificados (Teorema 1 acoplamento ótimo; Teorema 3 decomposição da ação; Teorema 5 Fisher–Odum). Mas a **ponte entre eles está postulada, não derivada**: a hipótese H4 ("a taxa de crescimento de um design é proporcional à potência útil reinvestida") é assumida, e é exatamente o ponto onde a crítica clássica ao MPP atinge.

O `otra.md` §7 esboça a derivação; falta transformá-la em teorema com hipóteses enumeradas e condição de falha demonstrada.

---

## 2. Modelo mínimo: recurso, consumidor, decompositor

Seja um ecossistema com $m$ **projetos** (designs) $k=1,\dots,m$, com abundância $z_k \ge 0$. Seja $Z = \sum_k z_k$ a abundância total.

### 2.1 Variáveis e parâmetros

| Símbolo | Significado | Dimensão |
|---------|-------------|----------|
| $z_k$ | abundância do projeto $k$ | biomassa |
| $P_k$ | potência útil por unidade do projeto $k$ | energia/tempo |
| $c_k > 0$ | energia específica para produção de nova biomassa | energia/biomassa |
| $\eta_k \in [0,1]$ | fração da potência reinvestida no projeto $k$ | adimensional |
| $m_k \ge 0$ | mortalidade/manutenção do projeto $k$ | 1/tempo |
| $C(Z)$ | limitação compartilhada (competição) | 1/tempo |

### 2.2 Balanço energético por projeto

A produção de nova biomassa do projeto $k$ é proporcional à potência reinvestida dividida pelo custo energético:

$$\dot z_k \;=\; z_k \left( \frac{\eta_k P_k}{c_k} \;-\; m_k \;-\; C(Z) \right)$$

**Hipóteses (H1–H3):**
- **H1 (balanço energético):** a taxa de crescimento é a potência reinvestida dividida pelo custo de produção, menos mortalidade e competição.
- **H2 (competição compartilhada):** $C(Z)$ é a mesma para todos os projetos (recurso comum limitante).
- **H3 (não-negatividade):** $z_k \ge 0$, $c_k > 0$, $\eta_k \in [0,1]$, $m_k \ge 0$.

### 2.3 Forma do replicador

Definindo:
$$f_k \;=\; \frac{\eta_k P_k}{c_k} - m_k, \qquad p_k \;=\; \frac{z_k}{Z}$$

obtemos (por diferenciação de $p_k = z_k/Z$):
$$\dot p_k \;=\; p_k \, (f_k - \bar f), \qquad \bar f \;=\; \sum_j p_j f_j$$

Este é o **replicador** — não postulado, mas **derivado** dos balanços H1–H3.

---

## 3. Teorema: derivação de H4 como caso particular

**Teorema B1 (Derivação de H4).** Sob as hipóteses H1–H3, se $\eta_k/c_k$ e $m_k$ são **homogêneos** entre projetos (i.e., $\eta_k/c_k = \gamma$ e $m_k = m$ para todo $k$), então:

$$f_k \;=\; \gamma \, P_k \;-\; m$$

e o replicador reduz-se a:

$$\dot p_k \;=\; p_k \, \gamma \, (P_k - \bar P)$$

onde $\bar P = \sum_j p_j P_j$. Este é **exatamente** o Teorema 5 (Fisher–Odum) do documento `01_formulacao_variacional_MPP.md`.

**Demonstração:** substituindo $\eta_k/c_k = \gamma$ e $m_k = m$ em $f_k$:
$$f_k = \gamma P_k - m$$
$$\bar f = \sum_j p_j (\gamma P_j - m) = \gamma \bar P - m$$
$$f_k - \bar f = \gamma(P_k - \bar P)$$
$$\dot p_k = p_k \gamma (P_k - \bar P) \quad \blacksquare$$

**Consequência:** a hipótese H4 ("a taxa de crescimento de um design é proporcional à potência útil reinvestida") é **válida apenas quando** $\eta_k/c_k$ e $m_k$ são homogêneos. Fora desse regime, a seleção maximiza $\eta_k P_k/c_k$ (potência **reprodutivamente convertida**), não $P_k$ (potência bruta).

---

## 4. Condição de falha do MPP

**Teorema B2 (Falha do MPP).** Sob H1–H3, a seleção favorece o projeto $i$ sobre o projeto $j$ (i.e., $p_i$ cresce relativamente a $p_j$) se e somente se:

$$\frac{\eta_i P_i}{c_i} - m_i \;>\; \frac{\eta_j P_j}{c_j} - m_j$$

**Corolário (contraexemplo clássico):** é possível que $P_i > P_j$ (projeto $i$ tem maior potência bruta) mas $\eta_i P_i/c_i < \eta_j P_j/c_j$ (projeto $j$ é selecionado). Isso ocorre quando:
- a eficiência de conversão $\eta_i/c_i$ de $i$ é muito menor que a de $j$, ou
- a manutenção $m_i$ de $i$ é muito maior que a de $j$.

**Exemplo numérico:** seja $\eta_i = 0.3$, $c_i = 2$, $m_i = 0.5$, $P_i = 10$ e $\eta_j = 0.8$, $c_j = 1$, $m_j = 0.1$, $P_j = 5$.
- $f_i = 0.3 \times 10 / 2 - 0.5 = 1.5 - 0.5 = 1.0$
- $f_j = 0.8 \times 5 / 1 - 0.1 = 4.0 - 0.1 = 3.9$
- $f_j > f_i$ mesmo com $P_i > P_j$ (10 > 5).

**Conclusão:** o MPP (máxima potência bruta) falha quando a eficiência de conversão ou a manutenção diferem entre projetos. A seleção maximiza **potência reprodutivamente convertida**, não potência bruta. Isso é o Teorema B2, e é a resposta à crítica de Månsson & McGlade (1993).

---

## 5. Fronteira de validade (condição analítica)

A condição de validade do MPP (máxima potência bruta como critério de seleção) é:

$$\frac{\eta_i}{c_i} \;=\; \frac{\eta_j}{c_j} \quad \text{e} \quad m_i \;=\; m_j \quad \forall i,j$$

Quando esta condição falha, o critério correto é a **potência reprodutivamente convertida** $\eta_k P_k/c_k - m_k$.

**Caracterização dos regimes:**

| Regime | Condição | Critério de seleção | Exemplo |
|--------|----------|---------------------|---------|
| Limitado por taxa | $\eta_i/c_i$ e $m_i$ homogêneos | $P_k$ (MPP válido) | Competição por luz em comunidade homogênea |
| Limitado por rendimento | $\eta_i/c_i$ ou $m_i$ heterogêneos | $\eta_k P_k/c_k - m_k$ (MPP falha) | Competição entre espécies com eficiências diferentes |

Esta fronteira é a resposta à Q3 do P02 ("Quais são as condições exatas de validade do MPP?").

---

## 6. Hipóteses enumeradas

| # | Hipótese | Tipo | Status |
|---|----------|------|--------|
| H1 | Balanço energético: $\dot z_k = z_k(\eta_k P_k/c_k - m_k - C(Z))$ | [H] | Assumida (base do modelo) |
| H2 | Competição compartilhada: $C(Z)$ é a mesma para todos | [H] | Assumida (recurso comum) |
| H3 | Não-negatividade: $z_k, c_k, \eta_k, m_k$ nas faixas válidas | [H] | Assumida |
| H4 | Reinvestimento: taxa de crescimento ∝ potência útil reinvestida | [H] | **Derivada** (Teorema B1, sob H1–H3 + homogeneidade) |
| H5 | Homogeneidade de $\eta/c$ e $m$ | [H] | Condição de validade do MPP (Teorema B2) |

**Rótulo epistêmico:**
- Teorema B1 (derivação de H4): **teorema** sob H1–H3 + homogeneidade.
- Teorema B2 (falha do MPP): **teorema** sob H1–H3.
- A homogeneidade H5 é uma **hipótese empírica** — não é derivada; deve ser verificada caso a caso.
- A verificação numérica (B6) é **numérica**, não prova.

---

## 7. Verificação numérica (tarefa B6)

A verificação numérica deve:
1. Reproduzir o Teorema 5 (Fisher–Odum) como caso particular (η, c, m homogêneos).
2. Demonstrar a condição de falha com contraexemplo numérico explícito (Teorema B2).
3. Estender `P03_verificacao_compendio.py` com os novos resultados.

**Implementação sugerida (Python stdlib):**
- Modelo de 2 projetos com parâmetros heterogêneos.
- Simular dinâmica do replicador.
- Verificar que o projeto com maior $P$ não é necessariamente o selecionado.
- Verificar que com homogeneidade, o Teorema 5 é recuperado.

---

## 8. Relação com as demais linhas

- **L1 (OTRA-V):** o funcional $\mathcal J$ usa $P_{use}^{op}$ (P05). A derivação de H4 (Teorema B1) justifica o termo de potência no funcional.
- **L3 (transformidade endógena):** a eficiência $\eta_k$ pode ser endógena (dependente de $\tau$). Teorema B2 mostra que heterogeneidade de $\eta$ causa falha do MPP — motivação para L3.
- **L6 (limites formais):** os teoremas B1 e B2 são válidos sob H1–H3. Se H1–H3 falham, os resultados não se aplicam — fronteira a ser mapeada por L6.

---

## 9. Marcos

| Marco | Prazo | Critério de aceitação | Status |
|-------|-------|----------------------|--------|
| **L2-M2** | mês 2 | Teorema 5 recuperado como caso particular; condição de falha demonstrada com contraexemplo numérico | 🟡 B1–B2 formalizados (P06); B3–B6 pendentes |
| **L2-M3** | mês 3 | Desigualdade em termos medíveis; verificada em ≥ 3 parametrizações | ⏳ |
| **L2-M4** | mês 4 | Nota técnica fechada; rótulos corretos | ⏳ |

---

## 10. Próximos passos (Fase B)

1. **B3** — Implementar a verificação numérica (replicador com 2 projetos, heterogêneos e homogêneos).
2. **B4** — Identificar condições de falha (contraexemplo numérico explícito).
3. **B5** — Verificar que Teorema 5 é caso particular.
4. **B6** — Extender `P03_verificacao_compendio.py` com os novos resultados.
5. **B2** — Formalizar balanços de massa-energia com competição (modelo R, C, D).
