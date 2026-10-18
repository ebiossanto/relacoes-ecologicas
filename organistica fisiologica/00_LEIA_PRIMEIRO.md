# Separação Organística/Fisiológica
## Dossiê de pesquisa — versão 0.1 (16/10/2026)

### Objetivo
Construir uma teoria matemática multiescala que conecte interações estocásticas individuais de organismos a variáveis macroscópicas de ecossistemas, reduzindo complexidade sem apagar silenciosamente os fluxos e a produção de entropia relevantes.

### Resultado desta versão
Este dossiê **não afirma ter resolvido uma lacuna universal da ecologia matemática**. A literatura já contém ferramentas próximas: coarse-graining, projeções de Mori–Zwanzig, processos de Markov agregados, teoria de redes ecológicas, mecânica estatística ecológica e inferência termodinâmica sob observação parcial. O espaço promissor é especificar uma construção operacional integrada, ecologicamente interpretável e testável que:
1. parte de um modelo microscópico estocástico explícito;
2. define uma partição/representação macroscópica;
3. deriva dinâmica efetiva e memória/resíduo;
4. transporta balanços de matéria e energia;
5. mede a informação termodinâmica que ficou oculta;
6. avalia erro preditivo e estabilidade sob mudanças de escala.

A novidade só poderá ser reivindicada depois de comparação bibliográfica sistemática e demonstração de vantagem sobre métodos existentes.

### Arquivos
- `01_PROBLEMA_E_REVISAO.md`: enunciado, escopo e relação com literatura.
- `02_OPERADOR_FORMAL.md`: definição do operador candidato e variantes.
- `03_PROPOSICOES_E_LIMITES.md`: resultados que podem ser provados, hipóteses e limites.
- `04_PLANO_COMPUTACIONAL.md`: protocolo reprodutível e pseudocódigo.
- `05_EXEMPLO_FINITO.md`: exemplo de agregação de Markov e perda de fechamento.
- `06_BIBLIOGRAFIA.md`: referências iniciais para aprofundar.
- `prototipo_operador.py`: protótipo mínimo, sem dependências externas.

### Convenções
- “Organístico” designa o nível de organismos/indivíduos e suas interações.
- “Fisiológico” designa processos funcionais e fluxos (metabolismo, ingestão, respiração, excreção, transferência de energia/matéria). O termo não significa que ecossistemas sejam literalmente organismos.
- “Renormalização” será usado em sentido operacional: transformação entre descrições em escalas diferentes. Não implica automaticamente um ponto fixo universal como na teoria de campos.
- A produção de entropia ecológica exige cuidado: entropia informacional, entropia termodinâmica e produção de entropia estocástica são conceitos distintos. O modelo precisa declarar qual grandeza calcula e sob quais hipóteses físicas.

### Critério de sucesso
Um resultado forte seria provar, em uma classe declarada de modelos, que o operador preserva exatamente os balanços escolhidos e oferece um limite quantitativo para a perda de informação dinâmica/termodinâmica, e então demonstrar em simulações que o limite é útil e a previsão melhora frente a agregações-base.
