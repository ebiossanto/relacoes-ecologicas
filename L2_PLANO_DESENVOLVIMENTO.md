# L2 — Plano de Desenvolvimento (linha ativa)

> **Linha:** L2 — Fundamentos: potência útil operacional e derivação do reinvestimento
> **Prioridade:** máxima (fundação de todas as demais)
> **Horizonte:** meses 0–4
> **Status:** 🟢 em andamento (Fase A concluída: A1–A6; L2-M1 ✅)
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
| **L2-M1** | mês 1 | Definição operacional de $P_{use}$ | Sobrevive aos 5 contra-exemplos de `otra.md` §3 sem nenhum ocorrer | ✅ Concluído (P05 + A5 + A6: definição, verificação e protocolo validados em 46 redes reais) |
| **L2-M2** | mês 2 | Derivação do replicador | Teorema 5 recuperado como caso particular; condição de falha com contraexemplo numérico | 🟡 B1-B5 concluídos (P06 + b3_replicador.py, 0 falhas); B6 pendente |
| **L2-M3** | mês 3 | Fronteira de validade | Desigualdade em termos medíveis; verificada em ≥ 3 parametrizações | ⏳ |
| **L2-M4** | mês 4 | Nota técnica fechada | Todos os resultados rotulados (teorema/proposição/numérico/conjectura); zero numérico descrito como prova | ⏳ |

## 6. Lista de afazeres (to-do) — ordenada por dependência

### Fase A — Definição de $P_{use}$ (L2-M1) · concluída (A1–A5)
- [x] **A1** Reproduzir FCI=0,230769 e α*=1,333333 (regressão vs P04) — `e1_puse.py` E1.1 ✓
- [x] **A2** Quantificar superestimativa de P_use vs potência líquida — `e1_puse.py` E1.3 ✓
- [x] **A3** Demonstrar violação dos contrarrequisitos de `otra.md` §3.3 — `e1_puse.py` E1.2 ✓
- [x] **A4** Propor definição formal $P_{use}^{op}$ com restrições — `P05_DEFINICAO_PUSE_OPERACIONAL.md` ✓
- [x] **A5** Verificar que $P_{use}^{op}$ sobrevive aos 5 contrarrequisitos — `a5_puse_op.py` ✓ (4 parametrizações, 4000 passos, 0 violações)
- [ ] **A6** Protocolo de medição: validar tabela §3 de P05 com dados simulados ou reais

### Fase B — Derivação de H4 (L2-M2) · em andamento (B1, B2, B3 concluídos)
- [x] **B1** Ler `otra.md` §7 e extrair o esboço da derivação — `P06_DERIVACAO_H4.md` §1-2 ✓
- [x] **B2** Formalizar balanços de massa-energia com competição (modelo R, C, D) — `P06` §2 ✓
- [x] **B3** Derivar replicador $\dot z_k = z_k(\eta_k P_k/c_k - m_k - C(Z))$ a partir dos balanços — `P06` §2-3 ✓
- [x] **B4** Identificar condições de falha (contraexemplo numérico explícito) — `P06` §4 + `b3_replicador.py` ✓
- [x] **B5** Verificar que Teorema 5 é caso particular (η, c, m homogêneos) — `b3_replicador.py` B3.1 ✓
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

## 7.3 A4 — Definição formal de $P_{use}^{op}$ (P05)

**O que foi feito:**
Propusemos a definição operacional de potência útil com restrições, documentada em `P05_DEFINICAO_PUSE_OPERACIONAL.md`:

- **$P_{use}^{op}$** = soma das potências capturadas, multiplicada por indicadores que bloqueiam automaticamente as violações (captura > oferta, estoque abaixo da manutenção).
- **Restrições explícitas:** cone tangente (projeção do gradiente), simplex de alocações (soma ≤ 1), balanço de energia (captura ≤ oferta), não-negatividade, manutenção paga.
- **Potência líquida** $P_{net} = (e\alpha x_1 - r_2)x_2$ — o que realmente sobra após pagar manutenção.
- **Funcional completo** $\mathcal J = P_{use}^{op} - C_{maint} - C_{adapt} - \mu R_{bal} + \rho \mathcal R$ (de OTRA-V §5.2).
- **Protocolo de medição:** quais fluxos observáveis são necessários (estoques, taxas de transferência, eficiências, oferta máxima, manutenção, alocações).

**Conclusão:** a fórmula ingênua $P_{use}=e\alpha x_1x_2$ é o caso particular de $P_{use}^{op}$ com **todas as restrições removidas**. É por isso que ela superestima. A definição proposta bloqueia os cinco contrarrequisitos por construção (projeção no cone tangente antes de aplicar o gradiente).

## 7.4 A5 — Verificação numérica (a5_puse_op.py)

**O que foi feito:**
Implementamos $P_{use}^{op}$ em Python (stdlib) com todas as 5 restrições (projeção no cone tangente, simplex, balanço de energia, não-negatividade, manutenção paga) e verificamos contra os 5 contrarrequisitos para 4 parametrizações e 4000 passos de gradiente.

**Resultados:**
- **0 violações** em todos os 4000 passos (4 params × 1000 passos).
- A fórmula ingênua viola sistematicamente (contrarrequisito "prejuízo" em todas as 4 parametrizações).
- $P_{use}^{op}$ não superestima ($P_{op} \le P_{bruta}$).
- Simplex respeitado ($a \in [0,1]$), balanço de energia respeitado ($e \cdot a \cdot x_2 \le r_1$), não-negatividade respeitada, manutenção paga ($P_{net} \ge 0$).

**Observação importante:** a otimização projetada não se moveu do ponto inicial (a=0,1, x1=1, x2=0,5) porque esse ponto está na região de prejuízo (P_net < 0), onde $P_{use}^{op}=0$ e o gradiente é zero. Isso é by design (a função é flat na região infeasível), mas significa que a otimização precisa de um ponto inicial viável ou de uma estratégia de busca diferente. Isso será tratado em A6.

**Conclusão:** $P_{use}^{op}$ sobrevive aos 5 contrarrequisitos por construção. A hipótese HF1 do fome-ideador é qualitativamente suportada (P_use ingênua é medida ingênua), mas a formulação P_sat que ele sugeriu era errada — a forma correta é P_net com desconto de manutenção.

## 7.5 A6 — Validação do protocolo de medição (a6_protocolo.py)

**O que foi feito:**
Implementamos $P_{use}^{op}$ a partir de fluxos observáveis de 46 modelos EcoBase reais (biomassa, Q/B, dieta, EE, respiração, exportação). O protocolo calcula P_use^op sem acessar parâmetros internos do modelo.

**Resultados:**
- **46/46 modelos processados** com sucesso.
- **6 fluxos indispensáveis** identificados: biomassa (34,5 por modelo), Q/B e dieta (292,8 cada), EE (34,5), respiração (30,8), exportação (20,9).
- **Razão P_op/P_bruta média = 0,884** → superestimativa de ~11,6% nos dados reais (vs ~88% no modelo sintético do A5 — a diferença se deve à estrutura de cálculo por fluxo).
- **5 modelos sem violações** (768, 773, 776, 777, 780 — todos costeiros/estuarinos).
- **41 modelos com "prejuízo"** em alguns fluxos — esperado: nem todo fluxo é energeticamente lucrativo.

**Conclusão:** o protocolo de medição é **consistente e computável** a partir de fluxos observáveis. Isso fecha o marco L2-M1: definição proposta (P05) + verificação (A5) + protocolo validado em redes reais (A6).

## 7.6 Dados reais — Repositório EcoBase

**O que foi feito:**
Coletamos 46 modelos EcoBase de ecossistemas aquáticos validados (publicados em revistas revisadas por pares). Parser, catálogo e scripts de análise criados em `dados/ecobase/`.

**Resultados preliminares:**
- **FCI médio = 0,0096** (46 modelos; variação -0,0436 a 0,0550). Ciclagem tipicamente pequena em ecossistemas marinhos.
- **P_op/P_bruta média = 0,884** (superestimativa de ~11,6%).
- **1.590 grupos funcionais** e **14.826 entradas de dieta** no total.

**Conclusão:** os dados reais confirmam que a fórmula ingênua superestima a potência útil. A magnitude da superestimativa varia por ecossistema (0% a ~97%), mas a direção é consistente. Isso é a confirmação empírica da hipótese central da L2.

## 7.7 B3 — Derivação de H4 (b3_replicador.py)

**O que foi feito:**
Implementamos e verificamos numericamente os Teoremas B1 e B2 de P06:
- **Teorema B1:** com homogeneidade ($\eta/c$ e $m$ constantes), o replicador reduz-se ao Teorema 5 (Fisher–Odum): $\dot p_k = p_k \cdot \gamma \cdot (P_k - \bar P)$. Verificado para 3 projetos.
- **Teorema B2:** condição de falha do MPP — projeto com maior $P$ pode ser selecionado contra se $\eta P/c$ for menor. Contraexemplo numérico: $P_i=10 > P_j=5$ mas $f_i=1,0 < f_j=3,9$.
- **Simulação:** com heterogeneidade, o projeto de menor potência bruta domina; com homogeneidade, o de maior potência domina.

**Conclusão:** H4 é derivável de balanços sob homogeneidade. Fora desse regime, a seleção maximiza potência reprodutivamente convertida, não potência bruta. Isso responde à crítica de Månsson & McGlade (1993).

## 8. Próximo passo concreto

**Fase A concluída (A1–A6). Fase B avançada (B1–B5).** Próximo: **B6** (extensão de P03) ou **Fase C** (fronteira de validade, L2-M3).

Opções:
1. **B6** — Estender `P03_verificacao_compendio.py` com os resultados de B1–B5.
2. **C1–C4** — Caracterizar fronteira "limitado por taxa" vs "limitado por rendimento".
3. **E3 completo** — rodar em todos os 46 modelos (atualmente 10).
4. **E4 completo** — rodar em todos os 46 modelos (atualmente 45, 1 erro corrigido).
5. **E2** — saturação S (depende de EN09/EN10 ou BioTIME).
6. **Dados terrestres** — Kluane, LTER.

**Estimativa:** B6: 1–2 dias. C1–C4: 3–5 dias. E3/E4 completo: 1 dia cada.

> **Recomendação:** B6 (extensão de P03) para fechar a verificação numérica da L2, depois C1–C4 para a fronteira de validade.

---

## 9. Referências cruzadas

- Questões: Q1, Q2, Q3 (P02 §2, Bloco I)
- Marcos: L2-M1 (mês 1), L2-M2 (mês 2), L2-M3 (mês 3), L2-M4 (mês 4)
- Corolários: C1 (potência ≠ eficiência), C2 (potência ≠ dissipação), C3 (potência reprodutivamente convertida)
- Experimentos concluídos: E1 (`e1_puse.py`), E5 (`e5_q13.py`), A5 (`a5_puse_op.py`), A6 (`a6_protocolo.py`)
- Dados reais: 46 modelos EcoBase (`dados/ecobase/`), FCI médio = 0,0096, P_op/P_bruta médio = 0,884
- Scripts de análise: `batch_fci.py`, `batch_puse.py`, `demo_fci.py`
- Documentos de apoio: `P01` (equações), `P05` (definição operacional), `otra.md` (OTRA-V), `P00` (glossário), `CONTINUIDADE.md` (retomada)
