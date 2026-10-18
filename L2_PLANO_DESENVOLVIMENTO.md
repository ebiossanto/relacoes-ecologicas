# L2 — Plano de Desenvolvimento (linha ativa)

> **Linha:** L2 — Fundamentos: potência útil operacional e derivação do reinvestimento
> **Prioridade:** máxima (fundação de todas as demais)
> **Horizonte:** meses 0–4
> **Status:** 🟢 em andamento (semana 1 do roadmap concluída: E1 + E5)
> **Questões:** Q1, Q2, Q3 (Bloco I — definições e fundamentos)
> **Documento de referência:** `P02_LINHAS_E_QUESTOES_DE_PESQUISA.md` §"L2" e §"Marcos"
> **Última atualização:** 18/10/2026

---

## 1. Objetivo (em uma frase)

> Estabelecer, com rigor de teorema, (i) uma **definição operacional de potência útil** $P_{use}$ distinta de dissipação, manutenção e custo de adaptação; (ii) a **derivação** da hipótese de reinvestimento H4 a partir de balanços explícitos; (iii) as **condições exatas de validade** do princípio de máxima potência, incluindo a caracterização do caso em que ele falha.

## 2. Por que esta linha vem primeiro

O documento `01_formulacao_variacional_MPP.md` já contém três teoremas verificados (Teorema 1 acoplamento ótimo; Teorema 3 decomposição da ação; Teorema 5 Fisher–Odum). Mas a **ponte entre eles está postulada, não derivada**: a hipótese H4 ("a taxa de crescimento de um design é proporcional à potência útil reinvestida") é assumida, e é exatamente o ponto onde a crítica clássica ao MPP atinge. O `otra.md` §7 já esboça a derivação; falta transformá-la em teorema com hipóteses enumeradas.

Sem L2, nenhuma das demais linhas (L1, L3, L4, L5) tem fundamento: se $P_{use}$ não está definida, não há o que otimizar, nem o que derivar, nem o que calibrar.

## 3. Escopo

- **Modelo mínimo:** recurso $R$, consumidor $C$, decompositor $D$, com balanço de carbono explícito.
- **Derivação do replicador** a partir de $\dot z_k = z_k(\eta_k P_k/c_k - m_k - C(Z))$.
- **Caracterização da fronteira** *limitado por taxa* × *limitado por rendimento*.

## 4. Entregáveis

1. Definição formal de $P_{use}$ com dimensão e protocolo de medição.
2. Teorema de derivação de H4 com hipóteses enumeradas e contraexemplos.
3. Teorema de falha do MPP (condição $\eta_i P_i/c_i < \eta_j P_j/c_j$ com $P_i > P_j$).
4. Verificação numérica correspondente (extensão de `P03_verificacao_compendio.py`).

## 5. Marcos e critérios de aceitação

| Marco | Prazo | Resultado | Critério de aceitação | Status |
|-------|-------|-----------|----------------------|--------|
| **L2-M1** | mês 1 | Definição operacional de $P_{use}$ | Sobrevive aos 5 contra-exemplos de `otra.md` §3 sem nenhum ocorrer | 🟡 Avançado (E1 quantificou a superestimativa; falta definição com restrições) |
| **L2-M2** | mês 2 | Derivação do replicador | Teorema 5 recuperado como caso particular; condição de falha com contraexemplo numérico | ⏳ |
| **L2-M3** | mês 3 | Fronteira de validade | Desigualdade em termos medíveis; verificada em ≥ 3 parametrizações | ⏳ |
| **L2-M4** | mês 4 | Nota técnica fechada | Todos os resultados rotulados (teorema/proposição/numérico/conjectura); zero numérico descrito como prova | ⏳ |

## 6. Lista de afazeres (to-do) — ordenada por dependência

### Fase A — Definição de $P_{use}$ (L2-M1) · em andamento
- [x] **A1** Reproduzir FCI=0,230769 e α*=1,333333 (regressão vs P04) — `e1_puse.py` E1.1 ✓
- [x] **A2** Quantificar superestimativa de P_use vs potência líquida — `e1_puse.py` E1.3 ✓
- [x] **A3** Demonstrar violação dos contrarrequisitos de `otra.md` §3.3 — `e1_puse.py` E1.2 ✓
- [ ] **A4** Propor definição formal $P_{use}^{op}$ com restrições (cone tangente + simplex + balanço de energia) — derivar de `otra.md` §9B
- [ ] **A5** Verificar que $P_{use}^{op}$ sobrevive aos 5 contra-exemplos (simulação)
- [ ] **A6** Protocolo de medição: quais fluxos observáveis são necessários

### Fase B — Derivação de H4 (L2-M2)
- [ ] **B1** Ler `otra.md` §7 e extrair o esboço da derivação
- [ ] **B2** Formalizar balanços de massa-energia com competição (modelo R, C, D)
- [ ] **B3** Derivar replicador $\dot z_k = z_k(\eta_k P_k/c_k - m_k - C(Z))$ a partir dos balanços
- [ ] **B4** Identificar condições de falha (contraexemplo numérico explícito)
- [ ] **B5** Verificar que Teorema 5 é caso particular (η, c, m homogêneos)
- [ ] **B6** Extensão de `P03_verificacao_compendio.py` com os novos resultados

### Fase C — Fronteira de validade (L2-M3)
- [ ] **C1** Caracterizar regime "limitado por taxa" vs "limitado por rendimento"
- [ ] **C2** Derivar desigualdade em termos medíveis
- [ ] **C3** Verificar em simulação para ≥ 3 parametrizações
- [ ] **C4** Mapear contraexemplos da literatura (Månsson & McGlade, Schneider & Kay)

### Fase D — Fechamento (L2-M4)
- [ ] **D1** Rotular cada resultado (teorema / proposição / numérico / conjectura)
- [ ] **D2** Nota técnica fechada (documento final da linha)
- [ ] **D3** Revisão cruzada com L1 (OTRA-V) e L6 (limites formais)

## 7. O que já foi feito nesta linha (resumo em linguagem simples)

**E1 — Testamos se a fórmula clássica de "potência útil" ($P_{use} = e \cdot \alpha \cdot x_1 \cdot x_2$) é confiável.**

- Reproduzimos exatamente os valores verificados do P04 (potência máxima α* = 1,33 e FCI = 0,230769) — isso garante que nosso código está correto.
- Descobrimos que a fórmula clássica **superestima** a potência real: em 249 pontos testados, ela diz que há mais potência disponível do que de fato há. Em alguns casos, diz que há potência positiva quando na realidade há **prejuízo** (potência líquida negativa).
- Também mostramos que ela ignora restrições físicas básicas: pode sugerir consumir mais energia do que a presa produz, alocar mais de 100% da biomassa, ou levar a especialização extrema que estereliza a base da cadeia alimentar.

**Conclusão:** a fórmula clássica só funciona no ponto de equilíbrio ideal. Fora dele — e sempre no mundo real, onde há restrições — ela é enganosa. Isso confirma que precisamos de uma definição melhor (tarefa A4).

**E5 — Testamos se a ordem de agregação de uma rede ecológica importa.**

- Construímos uma família de redes de 8 estados com "assimetria" controlável (s).
- Quando s=0 (agregação exata), as duas rotas de redução (etapa-a-etapa vs direta) dão o mesmo resultado — como esperado.
- Quando s>0 (agregação aproximada), as rotas **divergem** e a rota direta fica mais próxima da verdade. Ou seja: **agregar por etapas com aproximações acumula erro**.
- Também confirmamos operacionalmente a tese de E-11.6: o mesmo macroestado pode evoluir de formas diferentes dependendo da composição interna — o macroestado sozinho não basta para prever o futuro.

**Conclusão:** a ordem de redução importa quando há aproximação. Isso é relevante para L4 (agregação controlada) e reforça a necessidade de quantificar o erro (ΔHid).

## 8. Próximo passo concreto

**A4 — Propor a definição formal $P_{use}^{op}$ com restrições.**

- Derivar de `otra.md` §9B (cone tangente, simplex de alocações, balanço de energia).
- Documentar quais restrições são necessárias e por quê.
- Implementar em Python (stdlib) e testar contra os 5 contra-exemplos (A5).

**Estimativa:** 3–5 dias. Dependências: nenhuma (já temos E1 e E5 como base).

---

## 9. Referências cruzadas

- Questões: Q1, Q2, Q3 (P02 §2, Bloco I)
- Marcos: L2-M1 (mês 1), L2-M2 (mês 2), L2-M3 (mês 3), L2-M4 (mês 4)
- Corolários: C1 (potência ≠ eficiência), C2 (potência ≠ dissipação), C3 (potência reprodutivamente convertida)
- Experimentos concluídos: E1 (`e1_puse.py`), E5 (`e5_q13.py`)
- Experimentos pendentes na linha: E2, E3, E4 (semanas 2–3)
- Documentos de apoio: `P01` (equações), `otra.md` (OTRA-V), `P00` (glossário), `CONTINUIDADE.md` (retomada)
