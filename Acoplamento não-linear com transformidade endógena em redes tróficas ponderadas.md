# Acoplamento não-linear com transformidade endógena em redes tróficas ponderadas

Seção 2.2 — Inclusão Endógena da Qualidade Energética (Transformidade)

Status: proposta teórica. Proposições com esboço de prova; ainda sem validação empírica.

## 1. A lacuna e a tese

Modelos tróficos tradicionais usam fluxos brutos (J/dia) e coeficientes de transferência constantes. Na contabilidade de emergia (Odum), a transformidade τ (sej/J) mede a qualidade do fluxo, mas entra apenas como fator de conversão posterior, nunca como variável que realimenta os próprios coeficientes de transferência.

Tese: a transformidade pode ser promovida a operador dinâmico endógeno. A matriz de transferência passa a depender do estado, B = B(τ; C), onde C é a complexidade estrutural da rede. Isso torna o sistema um problema de ponto fixo (estático) ou de dinâmica não-linear (transitório), tratável com álgebra linear, tensores de terceira ordem e teoria espectral de redes ponderadas.

## 2. Formulação linear de referência (Leontief–Odum)

Rede com n compartimentos. Seja Qᵢ o fluxo de energia do produto do compartimento i (J/dia), eⱼ a emergia de entrada livre em j (sej/dia) e Yⱼ o fluxo de emergia de j (sej/dia). Defina bⱼᵢ como a fração do produto de i que chega a j.

Yⱼ = eⱼ + Σᵢ bⱼᵢ Yᵢ, isto é, Y = (I − B)⁻¹ e = L e

τⱼ = Yⱼ / Qⱼ, isto é, τ = D\_Q⁻¹ Y

L = (I − B)⁻¹ é a matriz de Leontief, bem definida quando ρ(B) < 1. Aqui B é constante: é exatamente a limitação a superar.

## 3. O tensor de acoplamento

Seja θₖ = ln(τₖ / τₖ⁰) o desvio logarítmico da transformidade em relação a uma referência. Definimos o tensor de acoplamento K ∈ ℝⁿˣⁿˣⁿ e o operador:

bⱼᵢ(τ; C) = bⱼᵢ⁰ · exp( Σₖ Kⱼᵢₖ θₖ ) · exp( −γ \[C(W) − C₀\] )

Interpretação: Kⱼᵢₖ é a sensibilidade logarítmica da transferência i→j à qualidade do compartimento k. Se Kⱼᵢₖ = 0 recupera-se o modelo linear. A forma exponencial garante bⱼᵢ ≥ 0 (matriz não-negativa, apta a Perron–Frobenius) e torna K diretamente interpretável como elasticidade.

Complexidade estrutural. Com pᵢⱼ = fluxo de emergia i→j sobre o total, usamos a informação mútua média (Ulanowicz): C(W) = Σ pᵢⱼ ln( pᵢⱼ / (pᵢ· p·ⱼ) ). Alternativas: conectividade algébrica λ₂ do Laplaciano ponderado L\_W = D − W, ou a entropia de fluxo. O parâmetro γ define se a complexidade facilita (γ < 0) ou penaliza (γ > 0) as transferências.

Hipótese de estrutura. Para identificabilidade, assumimos K de posto baixo (decomposição CP): Kⱼᵢₖ = Σᵣ λᵣ aⱼʳ bᵢʳ cₖʳ, com r pequeno. Isso reduz O(n³) parâmetros a O(rn).

## 4. Sistema fechado e dinâmica

Estado estacionário: Y = e + B(Y) Y, com τ = D\_Q⁻¹ Y.

Dinâmica (armazenamento de emergia com taxa de renovação unitária, reescalável): dY/dt = F(Y) = e + B(Y) Y − Y.

## 5. Resultados propostos

Defina fⱼᵢ = bⱼᵢ Yᵢ (fluxo de emergia i→j) e a matriz de realimentação de transformidade:

𝒟ⱼₖ = (1 / Yₖ) Σᵢ fⱼᵢ Kⱼᵢₖ  (parte do tensor)

A derivada do termo B(Y)Y é então B + 𝒟 (o termo extra 𝒟 é a contribuição endógena, ausente no modelo linear).

Proposição 1 (Jacobiano). Em um estado estacionário Y\*, DF = −(I − B − 𝒟).

Proposição 2 (estabilidade). Se B + 𝒟 ≥ 0 entrada a entrada (por exemplo, K ≥ 0), então Y\* é localmente assintoticamente estável sse ρ(B + 𝒟) < 1. Caso 𝒟 tenha sinais mistos, vale o critério geral: abscissa espectral de B + 𝒟 − I negativa, verificável por norma logarítmica.

Proposição 3 (correção de primeira ordem do espectro). Sendo u e v os autovetores de Perron à esquerda e à direita de B: ρ(B + 𝒟) ≈ ρ(B) + uᵀ𝒟v / uᵀv. O sinal de uᵀ𝒟v diz se a endogenia da transformidade aproxima ou afasta o sistema do limiar de instabilidade.

Proposição 4 (amplificador). A resposta do estado estacionário a perturbações nas entradas é dY\*/de = 𝒜 = (I − B − 𝒟)⁻¹. Como I − B − 𝒟 = (I − B)(I − L𝒟), vale 𝒜 = (I − L𝒟)⁻¹ L = L Σₘ (𝒟L)ᵐ. Cada termo da série é uma ordem de realimentação: a matriz de Leontief L é a ordem zero e as potências de 𝒟L são os ciclos de correção de qualidade.

Proposição 5 (existência e unicidade). Seja G(Y) = (I − B(Y))⁻¹ e. Então DG = (I − B)⁻¹ 𝒟 = L𝒟. Se existe um conjunto compacto convexo Ω, invariante por G, com ‖L𝒟‖ < 1 em Ω numa norma induzida, G é contração e o ponto fixo é único (Banach). Sem a contração, a existência segue de Brouwer; a unicidade pode falhar, o que seria interpretável como multiestabilidade de regimes de qualidade.

Proposição 6 (complexidade como correção de posto 1). O termo exp(−γ\[C − C₀\]) adiciona a 𝒟 o termo −γ (BY)(∇C)ᵀ, de posto 1. Com M = I − B − 𝒟, vale pela fórmula de Sherman–Morrison: (M + γ(BY)(∇C)ᵀ)⁻¹ = M⁻¹ − γ M⁻¹(BY)(∇C)ᵀM⁻¹ / (1 + γ (∇C)ᵀ M⁻¹ (BY)). A singularidade ocorre quando 1 + γ (∇C)ᵀ M⁻¹ (BY) = 0: condição explícita de bifurcação induzida pela complexidade.

Esboço das provas: P1 e P4 seguem da regra do produto e da derivada ∂bⱼᵢ/∂Yₖ = bⱼᵢ Kⱼᵢₖ / Yₖ (pois θₖ = ln Yₖ − ln Qₖ − const). P2 vem do teorema de Perron–Frobenius para matrizes de Metzler. P3 é a teoria de perturbação de autovalores simples. P5 é Banach/Brouwer. P6 é Sherman–Morrison. Falta completar: condições de invariância de Ω e controle de Qₖ, que na versão mais geral também depende do estado.

## 6. Teoria de redes adaptativas ponderadas

O grafo ponderado W(Y) = \[fⱼᵢ\] evolui com o estado. Propomos acompanhar: (i) o raio espectral ρ(W) como medida de ciclagem; (ii) λ₂ do Laplaciano como coesão; (iii) a informação mútua média C como complexidade; (iv) o índice de ciclagem de Finn. Pergunta aberta: sob quais condições a adaptação τ → B(τ) → W → C → B é uma dinâmica gradiente (ligando à seção 2.1, o princípio de máxima potência)?

## 7. Plano de validação

1. Simulação sintética: rede de 5 a 8 compartimentos (produtor, herbívoro, carnívoro, detritívoro, decompositor), K de posto 1 ou 2; verificar Proposições 2 a 6 numericamente (autovalores do Jacobiano, bifurcação em γ).
2. Identificação: com séries de fluxos, regressão em log de ln bⱼᵢ contra θ, com penalização esparsa (lasso) ou decomposição CP por mínimos quadrados alternados.
3. Dados reais: redes tróficas publicadas com emergia (por exemplo, estudos de Odum e sucessores) para estimar K e comparar a previsão de τ contra o modelo linear.
4. Critério de sucesso: o modelo com K ≠ 0 reduz o erro de previsão de τ com penalização por complexidade (AIC/BIC) em relação ao modelo linear.

## 8. Contribuição e limites

Contribuição: forma explícita (tensor K + operador exponencial) que fecha o laço transformidade → coeficientes → transformidade, com critério espectral de estabilidade (ρ(B+𝒟) < 1), amplificador em série de Neumann e condição de bifurcação por posto 1. Limites: a forma exponencial é uma escolha de modelagem (não um teorema); a regra de divisão de emergia em coprodutos é assumida; a calibração empírica ainda é hipotética.
