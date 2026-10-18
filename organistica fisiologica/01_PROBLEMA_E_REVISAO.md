# 1. Problema matemático e revisão de escopo

## 1.1 Formulação do problema
Considere um ecossistema microscópico como processo estocástico \(X_t\) em um espaço de estados \(\mathcal X\). Um estado pode incluir identidades/abundâncias de indivíduos, localização, recursos, estados fisiológicos, ambiente e eventos de interação. A dinâmica microscópica é especificada por um gerador \(L\) (tempo contínuo) ou por um núcleo de transição \(P\) (tempo discreto).

Uma descrição macroscópica é uma aplicação \(C:\mathcal X\to\mathcal Y\), por exemplo, agregando indivíduos por espécie, guilda funcional, classe de tamanho, compartimento trófico ou região. A variável observada é \(Y_t=C(X_t)\).

A pergunta central é: **quando existe uma dinâmica fechada para \(Y_t\), e quando não existe, como construir uma dinâmica efetiva que registre memória, ruído e fluxos ocultos de modo controlado?**

A simples equação de médias não resolve o problema em geral, pois:
- \(E[f(X)]\neq f(E[X])\) para dinâmicas não lineares;
- variáveis agregadas podem não formar um processo Markoviano;
- correlações entre indivíduos podem controlar as taxas de interação;
- duas microdinâmicas distintas podem produzir a mesma série macroscópica observada e diferentes fluxos internos;
- uma agregação pode ocultar correntes irreversíveis e, portanto, subestimar a produção de entropia.

## 1.2 Relação com a literatura
O problema não é virgem. Existem linhas muito próximas:
- mecânica estatística de sistemas ecológicos, incluindo teoria neutra e modelos de abundância;
- coarse-graining e modelos de resolução reduzida;
- projeção de Mori–Zwanzig, que produz dinâmica projetada com termo de memória e força residual;
- agregação/lumpability de cadeias de Markov;
- aproximações por momentos, mean-field, pair approximation e modelos baseados em indivíduos;
- termodinâmica estocástica e limites/inferência da produção de entropia a partir de trajetórias grosseiras;
- teoria de redes ecológicas entre níveis de organização.

Fontes iniciais são listadas em `06_BIBLIOGRAFIA.md`. Uma revisão formal deve rastrear citações e comparar definições, teoremas, algoritmos e métricas antes de qualquer alegação de originalidade.

## 1.3 Hipótese de contribuição
A contribuição potencial não é “inventar coarse-graining”. É propor e validar um **operador ecológico de renormalização com restrições de balanço e auditoria de informação**, combinando em um único procedimento:
1. mapa de agregação \(C\);
2. projeção probabilística sobre estados macro;
3. fechamento dinâmico ou memória explícita;
4. ledger de matéria/energia;
5. métrica de irreversibilidade observável e limite para irreversibilidade oculta;
6. critério de seleção de resolução baseado em erro e custo.

Nome de trabalho: **ORE-F — Operador de Renormalização Ecológica com Fechamento e Fluxos**. O nome é provisório e não é uma afirmação de novidade publicada.

## 1.4 Distinções obrigatórias
Não se deve tratar como equivalentes:
- entropia de Shannon \(H(p)=-\sum_i p_i\log p_i\);
- entropia física \(S\), que depende da descrição termodinâmica e unidades;
- produção de entropia estocástica, normalmente associada à razão entre probabilidades de trajetórias diretas e reversas;
- fluxo de energia, exergia e dissipação;
- diversidade ecológica, que pode usar índices derivados de Shannon mas não é automaticamente entropia termodinâmica.

Uma ecologia macroscópica não precisa conservar a “informação total” em sentido absoluto — uma representação reduzida perde detalhes por definição. O objetivo defensável é preservar exatamente os invariantes especificados e quantificar a perda das demais grandezas.

## 1.5 Escopo inicial recomendado
Começar com um sistema finito e pequeno: recurso \(R\), consumidor \(C\), decompositor \(D\), ambiente \(E\), com nascimento/morte, consumo, reciclagem e fluxo externo. Definir taxas, balanços e partição macro; provar resultados nesse modelo antes de ampliar para redes tróficas espaciais ou ecossistemas reais.
