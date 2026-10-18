# 05 — Lacunas Preenchidas (mapeamento L/F → HF/E)

Mapa entre as lacunas e os *low-hanging fruit* de `docs/research/05-LACUNAS_E_PISTAS.md` e as
hipóteses/experimentos deste diretório. "Preenchida" = há experimento proposto que a resolve
ou reduz; "parcial" = há experimento que a reduz parcialmente; "não" = fora do escopo.

## Lacunas formais (L)

| Lacuna (05-LACUNAS) | Severidade | Status | Hipótese/Experimento | Evidência |
|---------------------|-----------|--------|----------------------|-----------|
| L1 — P_use é apenas heurística (derivada de 2 estados, aplicada a ≥ 10) | Crítica | **Preenchida** | HF1 / E1 | P01 E-5.5; P02 Q13; outra.md §3.3 |
| L2 — Fórmula fechada para transformidade endógena | Crítica | Parcial | HF3 / E3 (τ*) | P01 E-2.3–E-2.6; P02 Q9 |
| L3 — P_use não prevê saturação de potência | Alta | **Preenchida** | HF2 / E1 | P01 E-9.4–E-9.6 |
| L4 — Hierarquia de η vs autovalores de MPP | Alta | Parcial | HF3 / E3 | P01 E-5.4–E-5.5; P02 Q9 |
| L5 — P_use não modela a fase de colapso | Alta | Parcial | HF2 / E1 (regime saturado) | P01 E-9.6 |
| L6 — Ausência de formalismo estocástico | Média | **Preenchida** | HF4 / E4 (ENA+Markovização) | P01 E-8.1–E-8.4; P02 Q17 |
| L7 — Ascendência e informação de Fisher não aplicadas a ENA | Média | **Preenchida** | CX-2, CX-4 (E2 estendido) | P01 E-10.1–E-10.5; E-9.3; P02 Q15, Q16 |
| L8 — Agregação hierárquica não estudada na MPP de redes | Média | **Preenchida** | HF5 / E5 (Q13) | P02 Q13; P04 |
| L9 — Ausência de implementação computacional | Média | **Preenchida** | lib_rede.py + E1–E5 | P03 (30 verificações); P04 |
| L10 — Dados empíricos de ENA em CSV escassos | Baixa | Parcial | E2/E4 (EN16/EN09/EN10) | G10 (Web of Life) |
| L11 — pacote `emergy` não existe em Python | Baixa | Não | — (fora do escopo; R16-R04 em R) | G12 |
| L12 — Falta de curadoria de repositórios ENA | Baixa | Não | — (R16-R04 em R) | G10, G12 |

## Low-hanging fruit (F)

| Fruit (05-LACUNAS) | Status | Hipótese/Experimento | Evidência |
|--------------------|--------|----------------------|-----------|
| F1 — Validar P_use em contrarreposições de 2 níveis | **Preenchida** | E1 | outra.md §3.3; P01 E-5.5 |
| F2 — Verificar saturação de P_use no regime superlinear | **Preenchida** | E1 | P01 E-9.4–E-9.6 |
| F3 — Testar a restrição da hierarquia de η em malha empírica | Parcial | E3 (secundário) | P01 E-5.5; P02 Q9 |
| F4 — Verificar o balanço de produção em simulação | **Preenchida** | E3 | P01 E-10.2 |
| F5 — Implementar lumping exato e aprox. | **Preenchida** | E4 | P01 E-8.1–E-8.4 |
| F6 — Construir malha de referência ENA em CSV | Parcial | E2/E4 (EN16/EN09/EN10) | G10; F10 (hash) |
| F7 — Calcular ascendência e FI em subgrafo empírico | **Preenchida** | E2 estendido | P01 E-10.1, E-9.3 |
| F8 — Testar H4 em simulação | Parcial | E1 (saturação × reinvestimento) | P02 Q15; P01 E-2.3 |
| F10 — Arquivar datasets com hash e espelhos | Parcial | E2/E4 (documentação) | F10 |

## Resumo

| Status | Lacunas | Fruits |
|--------|---------|--------|
| Preenchida | L1, L3, L6, L7, L8, L9 | F1, F2, F4, F5, F7 |
| Parcial | L2, L4, L5, L10 | F3, F6, F8, F10 |
| Não | L11, L12 | — |

**Total: 6/12 lacunas preenchidas, 4 parcialmente; 5/9 fruits endereçados.**
