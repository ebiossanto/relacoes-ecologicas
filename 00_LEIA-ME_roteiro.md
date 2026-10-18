# Pacote: Formulação Dinâmica e Variacional do MPP (Odum)

## Conteúdo
- `01_formulacao_variacional_MPP.md` — texto principal da seção 2.1 (modelo, teoremas, exemplo, limites).
- `02_verificacao_numerica.py` — verifica numericamente os Teoremas 1, 3, 5, a Proposição 2 e o exemplo trófico.
- `03_saida_verificacao.txt` — saída da execução (todos os resultados concordam com as fórmulas; o $\max \dot V\approx 3\times10^{-13}$ é ruído numérico).

## Estrutura lógica em uma linha
Acoplamento ótimo (E1) → ação estocástica $I=\mathcal A-\tfrac12W$ e Lyapunov $V$ (E2) → seleção por reinvestimento, $\dot{\bar P}=\gamma\,\mathrm{Var}(P)\ge0$ (E3).

## Resultado-chave do exemplo
Cadeia de 2 níveis: o projeto de máxima potência estabiliza a presa em $K/2$ (rendimento máximo sustentável), com $P^*=e\,r_1^2/(4a_{11})$.

## Próximos passos sugeridos
1. Derivar H4 (reinvestimento) de um balanço de massa-energia com competição explícita.
2. Unificar $V(x;\theta)$ e $P_u(\theta)$ numa única função de Lyapunov em duas escalas.
3. Testar o exemplo em redes de 3+ níveis e com ruído demográfico.
4. Calibrar com redes empíricas (Ecopath / Ulanowicz).
5. Conferir as referências e o enquadramento das citações antes de publicar.
