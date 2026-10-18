# P05 — Definição Operacional de Potência Útil ($P_{use}^{op}$)

> **Documento P05** · versão 1.0 · 18/10/2026
> **Linha:** L2 — Fundamentos (marco **L2-M1**)
> **Status:** proposição (a verificar numericamente — tarefa A5)
> **Fontes:** `otra.md` §§5.2, 5.3, 7 (OTRA-V); `P01` E-5.5, E-9.4, E-9.6; `P02` Q1, L2-M1; `e1_puse.py` (resultados E1).
> **Motivação:** E1 mostrou que a fórmula ingênua $P_{use}=e\alpha x_1 x_2$ superestima a potência real em 249/500 pontos e é positiva onde há prejuízo líquido. Falta uma definição que sobreviva aos cinco contrarrequisitos de `otra.md` §3.3.

---

## 1. Por que uma definição *operacional* e não apenas formal

A fórmula $P_{use}=e\alpha x_1x_2$ (P01 E-5.5) é **dimensionalmente consistente** mas **fisicamente ingênua**: ela não distingue o que é capturado do que é efetivamente convertido em biomassa, nem impõe que a captura não exceda a oferta, nem que as alocações somem no máximo 1, nem que a manutenção seja paga antes de contar "potência útil". Os cinco contrarrequisitos de `otra.md` §3.3 (coeficientes negativos, transferência > energia disponível, criação aparente de biomassa, soma de alocações > 1, especialização-extremo-then-colapso) são **violações sistemáticas** da fórmula ingênua, demonstradas numericamente em E1.

Uma definição *operacional* deve:
1. Ser computável a partir de **fluxos observáveis** (estoques $x_i$, taxas de transferência $F_{ij}$, eficiências $\eta_i$).
2. Impor **restrições físicas** como parte da própria definição, não como correção posterior.
3. Produzir, quando maximizada sob as restrições, um ponto que seja **fisicamente realizável** (energeticamente viável, com alocações somando ≤ 1, com manutenção paga).

---

## 2. Definição formal

Seja uma rede ecológica com $n$ compartimentos, estados $x_i\ge 0$ (biomassa ou energia), e matriz de acoplamento $A=(a_{ij})$ com $a_{ij}\in[0,1]$ (fração da potência do compartimento $i$ alocada a $j$).

### 2.1 Potência bruta (intake) — a fórmula ingênua

$$P_{\text{bruta}}(x,A) \;=\; \sum_{i,j} e_i\, a_{ij}\, x_i\, \phi_{ij}(x)$$

onde $\phi_{ij}(x)$ é a taxa de transferência por unidade de estado (ex.: $\alpha x_j$ no modelo presa-consumidor). Esta é a fórmula de E1; **não é** $P_{use}$.

### 2.2 Potência útil operacional — a definição proposta

$$\boxed{P_{use}^{op}(x,A) \;=\; \sum_{i,j} \eta_{ij}\, a_{ij}\, x_i\, \phi_{ij}(x) \;\cdot\; \mathbb{1}_{\{e_i a_{ij} x_i \phi_{ij}(x) \le F_{i,\max}\}} \;\cdot\; \mathbb{1}_{\{x_i \ge x_{i,\min}\}}}$$

com os seguintes termos e restrições:

| Símbolo | Significado | Restrição associada |
|---------|-------------|---------------------|
| $\eta_{ij}\in[0,1]$ | eficiência de conversão de $i$ em $j$ (energia disponível / energia capturada) | $0\le \eta_{ij}\le 1$ |
| $a_{ij}$ | fração da potência de $i$ alocada a $j$ | **simplex:** $a_{ij}\ge 0$, $\sum_j a_{ij}\le 1$, $\sum_i a_{ij}\le 1$ |
| $x_i$ | estoque do compartimento $i$ | $x_i\ge 0$ (não-negatividade) |
| $\phi_{ij}(x)$ | taxa de transferência por unidade de estado | depende de $x$ |
| $F_{i,\max}$ | oferta máxima de energia do compartimento $i$ (produtividade líquida) | **balanço de energia:** $e_i a_{ij} x_i \phi_{ij}(x) \le F_{i,\max}$ |
| $x_{i,\min}$ | estoque mínimo viável (manutenção basal) | **manutenção paga:** $x_i \ge x_{i,\min}$ antes de contar potência útil |

### 2.3 Potência líquida (o que realmente sobra)

A potência que o nível $i$ **realmente entrega** após pagar manutenção é:

$$P_{\text{net},i}(x,A) \;=\; \left(\sum_j \eta_{ij} a_{ij} x_i \phi_{ij}(x) \;-\; m_i x_i\right)$$

onde $m_i$ é a taxa de manutenção por unidade de estoque. Esta é a grandeza que E1 mostrou que a fórmula ingênua ignora (resultando em $P_{use}$ positiva onde há prejuízo).

### 2.4 Funcional ecoenergético completo (OTRA-V §5.2)

A maximização não é de $P_{use}^{op}$ isolada, mas do funcional restrito:

$$\mathcal J(x,A) \;=\; P_{use}^{op}(x,A) \;-\; C_{\text{maint}}(x,A) \;-\; C_{\text{adapt}}(A) \;-\; \mu\, R_{\text{bal}}(x,A) \;+\; \rho\,\mathcal R(A,x)$$

com:
- $C_{\text{maint}}(x,A) = \sum_i m_i x_i$ (custo de manutenção, já descontado em $P_{net}$ mas mantido explícito para auditoria);
- $C_{\text{adapt}}(A) = \frac{\lambda}{2}\|A\|_F^2$ (penalização de complexidade — impede crescimento ilimitado dos acoplamentos);
- $R_{\text{bal}}(x,A) = \frac{1}{2}\|S\,v(x,A)+u-\ell\|^2$ (penalização de violação de balanço);
- $\mathcal R(A,x)$ = termo de resiliência (capacidade de recuperação).

### 2.5 Dinâmica projetada (OTRA-V §5.3)

A regra adaptativa é o **fluxo de gradiente restrito**:

$$\varepsilon \dot A \;=\; \Pi_{T_{\mathcal A}(A)}\!\left[ M(A,x)\,\nabla_A \mathcal J(x,A) \right]$$

onde:
- $\varepsilon>0$ controla a escala adaptativa;
- $M(A,x)$ é matriz de mobilidade positiva semidefinida;
- $T_{\mathcal A}(A)$ é o **cone tangente** ao conjunto admissível $\mathcal A$;
- $\Pi_{T_{\mathcal A}(A)}$ é a **projeção** sobre direções fisicamente permitidas.

**Esta projeção é o que impede os cinco contrarrequisitos de ocorrerem:** o gradiente é projetado no cone tangente antes de ser aplicado, garantindo que a trajetória nunca saia do conjunto admissível $\mathcal A$.

### 2.6 Conjunto admissível $\mathcal A$ (restrições explícitas)

$$\mathcal A \;=\; \left\{ A \in \mathbb R^{n\times n} \;:\; \begin{array}{l}
a_{ij} \ge 0 \quad \forall i,j \\
\sum_j a_{ij} \le 1 \quad \forall i \quad \text{(alocação não excede 100\%)} \\
\sum_i a_{ij} \le 1 \quad \forall j \quad \text{(recepção não excede 100\%)} \\
e_i a_{ij} x_i \phi_{ij}(x) \le F_{i,\max} \quad \forall i,j \quad \text{(balanço de energia)} \\
x_i \ge x_{i,\min} \quad \forall i \quad \text{(manutenção paga)}
\end{array} \right\}$$

---

## 3. Protocolo de medição (o que observar)

Para calcular $P_{use}^{op}$ em um ecossistema real ou simulado, são necessários:

| Grandeza | Símbolo | Como medir |
|----------|---------|------------|
| Estoques | $x_i$ | biomassa (g/m²) ou energia (J/m²) por compartimento |
| Taxas de transferência | $F_{ij}$ | fluxo de matéria/energia $i\to j$ (g/m²/d ou J/m²/d) |
| Eficiências | $\eta_{ij}$ | razão energia disponível / energia capturada (adimensional) |
| Oferta máxima | $F_{i,\max}$ | produtividade líquida do compartimento $i$ (ex.: fotossíntese líquida) |
| Manutenção | $m_i$ | respiração basal por unidade de estoque |
| Alocções | $a_{ij}$ | fração da potência de $i$ dirigida a $j$ (inferida de $F_{ij}/F_{i,\text{total}}$) |

**Regra de ouro:** se algum dos cinco contrarrequisitos de `otra.md` §3.3 ocorrer (coeficiente negativo, transferência > oferta, criação de biomassa, soma de alocações > 1, especialização-extremo-then-colapso), a medição é **inválida** e deve ser rejeitada ou corrigida.

---

## 4. Verificação dos cinco contrarrequisitos (tarefa A5)

A definição proposta deve ser testada numericamente:

| Contrarrequisito (`otra.md` §3.3) | Mecanismo de bloqueio em $P_{use}^{op}$ | Teste numérico |
|---|---|---|
| Coeficientes negativos | Cone tangente + $a_{ij}\ge 0$ | Varredura: nenhum $a_{ij}<0$ em 10⁴ passos de gradiente |
| Transferência > energia disponível | Balanço $e_i a_{ij} x_i \phi_{ij} \le F_{i,\max}$ | Razão captura/oferta ≤ 1 em todos os pontos |
| Criação aparente de biomassa | Conservação de massa no balanço | $\sum \dot x_i \le$ entrada total |
| Soma de alocações > 1 | Simplex $\sum_j a_{ij}\le 1$ | Soma ≤ 1 em todos os pontos |
| Especialização-extremo-then-colapso | Penalização $C_{adapt}$ + termo de resiliência $\rho\mathcal R$ | α alto não estereliza a base (x₁* mantém-se acima de x_{1,min}) |

**Critério de aceitação (L2-M1):** a definição sobrevive aos cinco contrarrequisitos sem nenhum deles ocorrer, em simulação para ≥ 3 parametrizações.

---

## 5. Relação com a fórmula ingênua

A fórmula $P_{use}=e\alpha x_1x_2$ (E1) é o **caso particular** de $P_{use}^{op}$ quando:
- $n=2$ (presa-consumidor),
- $\eta_{12}=e$ (eficiência constante),
- $a_{12}=\alpha$ (alocação única),
- $F_{1,\max}=\infty$ (sem balanço de energia — **irrealista**),
- $x_{1,\min}=0$ (sem manutenção basal — **irrealista**),
- $C_{adapt}=0$, $R_{bal}=0$, $\mathcal R=0$ (sem restrições).

Ou seja: a fórmula ingênua é $P_{use}^{op}$ com **todas as restrições removidas**. É por isso que ela superestima: ela ignora os limites que o mundo real impõe. E1 quantificou exatamente isso.

---

## 6. Próximos passos

- **A5** — Implementar $P_{use}^{op}$ em Python (stdlib) e verificar os cinco contrarrequisitos (simulação para ≥ 3 parametrizações).
- **A6** — Protocolo de medição: quais fluxos observáveis são necessários (tabela §3 já lista; falta validar com dados reais ou simulados).
- **B1–B6** — Derivação de H4 (L2-M2), usando esta definição como ponto de partida.

---

## 7. Rótulo epistêmico

- A **definição** (§2.2) é uma **proposta** — não é teorema nem hipótese testada. É a contribuição original da linha L2.
- A **monotonicidade** $d\widehat{\mathcal J}/dt \ge 0$ (otra.md §6) é um **teorema condicionado** às hipóteses 1–6 listadas em §6 do `otra.md` (equilíbrio estável, diferenciabilidade, adaptação lenta, mobilidade positiva semidefinida, etc.).
- A **sobrevivência aos contrarrequisitos** (§4) é uma **conjectura numérica** até ser verificada em A5.
- Zero resultado numérico deve ser descrito como prova (regra L2-M4).
