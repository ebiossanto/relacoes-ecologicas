# 5. Exemplo finito: agregação que perde fechamento

Considere quatro microestados \(x_1,x_2,x_3,x_4\). Agrupe \(x_1,x_2\) em macroestado \(A\) e \(x_3,x_4\) em macroestado \(B\). Suponha taxas de saída de \(A\):
- de \(x_1\) para \(B\): taxa total \(1\);
- de \(x_2\) para \(B\): taxa total \(4\).

A soma das taxas de saída do bloco \(A\) não é constante dentro do bloco. Logo a condição de lumpability falha. Se o sistema acabou de entrar em \(A\) a partir de um caminho que favorece \(x_1\), a chance de sair de \(A\) difere daquela após uma história que favorece \(x_2\). O macroestado atual \(A\), sozinho, não contém informação suficiente para prever a próxima transição.

## O que o exemplo demonstra
A agregação instantânea da distribuição é exata, mas a dinâmica macro não necessariamente fecha. Para corrigir:
1. refinar o macroestado para distinguir \(x_1\) de \(x_2\);
2. adicionar uma variável auxiliar que estime a composição condicional dentro de \(A\);
3. usar um modelo com memória;
4. aceitar uma aproximação Markoviana, mas quantificar seu erro.

## Extensão termodinâmica
Adicione pares de transições reversíveis com taxas assimétricas e ciclos internos dentro de \(A\). Esses ciclos podem transportar corrente e produzir entropia sem alterar o macroestado. Uma observação que registra apenas \(A/B\) pode não detectar a corrente interna. Portanto, uma teoria que relata apenas as transições macro não pode presumir que contabilizou toda a irreversibilidade microscópica.

## Pergunta experimental
Qual é o menor conjunto de variáveis auxiliares — estado fisiológico, taxa metabólica, fluxo de recurso, correlação espacial ou idade do estado — que torna a predição macro suficientemente fechada para o objetivo escolhido? Isso pode ser formulado como seleção de estado com validação fora da amostra.
