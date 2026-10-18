# 4. Plano computacional e protocolo de validação

## Etapa A — modelo de brinquedo auditável
Use uma cadeia de Markov contínua finita com estados microscópicos que distinguem, por exemplo, dois microestados fisiológicos dentro da mesma classe de abundância. A partição macro apaga essa distinção. Defina taxas assimétricas para que o estado fisiológico oculto altere a probabilidade de consumo, mortalidade ou transferência de energia.

Saídas obrigatórias:
- matriz geradora \(L\);
- partição \(C\);
- teste de lumpability;
- gerador macro exato, se houver;
- aproximação macro e erro, se não houver;
- trajetórias micro e macro;
- fluxos contabilizados;
- produção de entropia micro e estimativa macro, quando aplicável.

## Etapa B — comparar quatro baselines
1. **Mean-field:** dinâmica para médias/abundâncias.
2. **Agregação Markoviana ingênua:** estimação de transições macro ignorando história.
3. **ORE-F sem memória:** mantém os balanços, mas aproxima por Markov.
4. **ORE-F com memória/variáveis auxiliares:** adiciona núcleo de memória ou estatísticas de estado oculto.

Não se pode afirmar superioridade comparando apenas com um baseline deliberadamente fraco.

## Etapa C — métricas
- erro preditivo fora da amostra: log-score, Brier score ou erro de trajetória conforme a variável;
- erro de balanço relativo para cada substância/fluxo;
- erro de distribuição estacionária e tempos de primeira passagem;
- divergência entre transições macro previstas e empíricas;
- dependência histórica residual: testar se \(P(Y_{t+\Delta}|Y_t)\) muda quando condicionada à história;
- discrepância termodinâmica em modelos onde a definição microscópica é conhecida;
- custo computacional e número de parâmetros.

Usar intervalos de confiança e replicações independentes. Separar conjuntos de treino, validação e teste por trajetória/condição inicial, evitando vazamento temporal.

## Etapa D — robustez
Variar:
- partição por espécie vs. guilda funcional;
- tamanho do bloco espacial;
- janela temporal \(\Delta t\);
- taxa de heterogeneidade individual;
- força de interação;
- taxa de renovação/reciclagem;
- ruído ambiental;
- proporção de observáveis não medidos.

Uma teoria multiescala deve dizer quando falha. Mapear fronteiras entre regime aproximadamente Markoviano e regime com memória significativa.

## Etapa E — ecossistema de referência
Após o modelo finito, avançar para uma rede recurso–consumidor–decompositor com balanço explícito de carbono ou energia. Escolher unidades e fluxos coerentes; distinguir energia de biomassa e evitar somar grandezas incompatíveis. Validar com séries temporais de abundância e, quando disponíveis, produtividade, respiração, detrito e nutrientes.

## Pseudocódigo
```text
INPUT: microscopic generator L, initial distribution mu0,
       coarse map C, conserved quantities q, event fluxes j

1. Verify L is a valid generator.
2. Compute macro partition blocks induced by C.
3. Test strong lumpability:
       for each block B, B', compare sum_{z in B'} L[x,z]
       across all x in B.
4. If exact:
       construct macro generator L_C.
   Else:
       fit macro Markov and memory-augmented candidates.
5. Simulate independent microscopic trajectories.
6. Aggregate trajectories through C.
7. Estimate prediction, balance, memory, and thermodynamic errors.
8. Compare against baselines on held-out trajectories.
9. Repeat across partitions and parameters.
10. Report failure regimes, uncertainty, and computational cost.
```

## Plano de publicação em marcos
**M1 — nota matemática:** definições, proposições-padrão, contraexemplo de não-fechamento e código mínimo.

**M2 — artigo metodológico:** ORE-F como procedimento operacional, critérios de seleção de escala, fluxos e memória; comparação controlada com baselines.

**M3 — aplicação ecológica:** rede trófica com dados e hipótese ecológica concreta.

**M4 — generalização:** condições analíticas para limites de erro, consistência aproximada e certificados de irreversibilidade oculta.

Não saltar diretamente de M1 para afirmações universais sobre ecossistemas.
