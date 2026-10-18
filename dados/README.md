# Repositório de Dados — Programa de Ecologia Teórica

> **Local:** `D:\Biblioteca\Relações ecologicas\dados\`
> **Objetivo:** dados reais, validados, de estudos publicados, para uso nos experimentos do programa (P_use, ENA, FCI, lumpability, eco-exergia).
> **Política:** nenhum dado de campo próprio. Tudo provém de bases públicas com referência bibliográfica.
> **Última atualização:** 18/10/2026

---

## Estrutura

```
dados/
├── README.md                    # este arquivo
├── catalogo_geral.csv           # índice de todas as fontes de dados
├── ecobase/                     # modelos EcoBase (Ecopath with Ecosim)
│   ├── README.md                # documentação específica
│   ├── CATALOGO.md              # tabela de 35 modelos parseados
│   ├── catalogo.csv             # catálogo programático
│   ├── parse_ecobase.py         # parser XML -> CSV/JSON
│   ├── catalogo_ecobase.py      # gerador de catálogo
│   ├── raw/                     # XML brutos (SOAP responses)
│   │   ├── model_<id>.txt       # entrada (biomassa, P/B, Q/B, EE, GE, etc.)
│   │   └── model_<id>_output.txt # saída (dieta, capturas, etc.)
│   └── parsed/                  # dados estruturados
│       ├── <id>_<nome>_metadata.json
│       ├── <id>_<nome>_groups.csv
│       └── <id>_<nome>_diet.csv
└── (futuras fontes: bioTIME, LTER, etc.)
```

## Fontes de dados

### 1. EcoBase (Ecopath with Ecosim) — 35 modelos

**Fonte:** http://ecobase.ecopath.org/ — base de dados aberta de modelos EwE publicados na literatura científica.
**Tipo:** redes tróficas aquáticas (marinhas, estuarinas, lagunares, de recife).
**Dados por modelo:** biomassa por grupo, P/B, Q/B, eficiência de produção (EE), eficiência de crescimento (GE), respiração, emigração/imigração, exportação, mortalidade, matriz de dieta (presas × predadores, proporções), capturas por frota.
**Validação:** todos os modelos foram publicados em artigos revisados por pares (referência incluída nos metadados).
**Acesso:** SOAP web service (`soap-client.php?no_model=<id>`). Script `parse_ecobase.py` converte XML → CSV/JSON.
**Total:** 35 modelos, 1243 grupos, 11434 entradas de dieta.
**Citação obrigatória:** Colleter et al. (2013, 2015) + referência original de cada modelo usado.

### 2. BioTIME — Séries temporais de biodiversidade (46 modelos → 12M registros)

**Fonte:** https://biotime.st-andrews.ac.uk/ (Dornelas et al. 2025, Global Ecol. Biogeogr.)
**Tipo:** séries temporais de abundância/biomassa por espécie em locais monitorados.
**Registros:** ~12 milhões (198 estudos, 3 realms: marinho, terrestre, dulcícola).
**Licença:** varia por estudo (CC0, CC-BY, ODC-By, ODbL, PDDL).
**Dados locais:** metadados (2,43 MB) + raw data (183,75 MB ZIP, 1,46 GB CSV) — não versionado no git (muito grande).
**Uso planejado:** Q14 (monotonicidade dA/dt, dTST/dt, dEx/dt); validação de P_use em séries temporais.
**Documentação:** `dados/biotime/README.md`.

### 3. (Futuras) LTER — dados de ecossistemas de longo prazo
**Fonte:** https://lternet.edu/ e https://portal.edirepository.org/
**Tipo:** séries temporais de biomassa, fluxos, clima em sítios LTER.
**Uso planejado:** Q14 (monotonicidade), validação de P_use em séries temporais.
**Status:** não baixado ainda.
**Fonte:** https://lternet.edu/ e https://portal.edirepository.org/
**Tipo:** séries temporais de biomassa, fluxos, clima em sítios LTER.
**Uso planejado:** Q14 (monotonicidade), validação de P_use em séries temporais.
**Status:** não baixado ainda.

## Como usar

### Ler um modelo parseado (Python stdlib)

```python
import csv, json

# Metadados
with open('dados/ecobase/parsed/2_Alaska_Prince_William_Sound_metadata.json') as f:
    meta = json.load(f)
print(meta['model_name'], meta['reference'])

# Grupos (biomassa, P/B, Q/B, EE, GE, ...)
with open('dados/ecobase/parsed/2_Alaska_Prince_William_Sound_groups.csv') as f:
    groups = list(csv.DictReader(f))
for g in groups[:3]:
    print(g['group_name'], g['biomass'], g['pb'], g['qb'], g['ee'])

# Dieta (matriz de interações)
with open('dados/ecobase/parsed/2_Alaska_Prince_William_Sound_diet.csv') as f:
    diet = list(csv.DictReader(f))
# proporção de cada presa na dieta de cada predador
for d in diet[:5]:
    print(d['predator'], 'come', d['prey_name'], d['proportion'])
```

### Calcular FCI (Finn Cycling Index) de um modelo

```python
import csv, math

# Carregar grupos e dieta
# ... (ver P03_verificacao_compendio.py bloco B8 para a fórmula)
# FCI = (tr(N) - n) / tr(N), N = (I - G)^-1, G[j,i] = F_ij / T_i
```

### Calcular P_use de um modelo

```python
# P_use^op = sum_i (eta_ij * a_ij * x_i * phi_ij) com restrições
# Ver P05_DEFINICAO_PUSE_OPERACIONAL.md para a definição completa
# e a5_puse_op.py para a implementação
```

## Citação

Ao usar dados do EcoBase, cite:
- Colleter, M., Valls, A., Guitton, J., Morissette, L., Arreguín-Sánchez, F., Christensen, V., Gascuel, D., Pauly, D. (2013). EcoBase: a repository solution to gather and communicate information from EwE models. Fisheries Centre Research Report, 21(1).
- Colleter, M., Valls, A., Guitton, J., Gascuel, D., Pauly, D., Christensen, V. (2015). Global overview of the applications of the Ecopath with Ecosim modeling approach using the EcoBase models repository. Ecological Modelling, 302: 42-53.
- **E a referência original de cada modelo usado** (listada no campo `reference` dos metadados).

## Licença e termos de uso

- EcoBase: dados acessíveis sob o acordo de acesso do EcoBase (citar referências originais).
- BioTIME: licenças variam por estudo (CC0, CC-BY, ODC-By, etc.).
- LTER/EDI: termos de uso variam por dataset.

**Regra do projeto:** toda análise publicada deve listar, no apêndice, todos os modelos/datasets usados com suas referências originais.

## Resultados preliminares (dados reais, 46 modelos)

### FCI (Finn Cycling Index)
- **Média:** 0.0096 (variação: -0.0436 a 0.0550)
- A maioria dos modelos marinhos tem FCI baixo (< 0.03), consistente com a literatura (ciclagem é tipicamente pequena em ecossistemas marinhos).
- Alguns modelos apresentam FCI negativo (problema numérico na através-fluxo), a ser investigado.

### P_use (potência útil)
- **Razão média P_op/P_bruta = 0.122** → a fórmula ingênua superestima em ~87.8% em média.
- Variação: 0.000 a 0.437 (alguns modelos têm maior concordância, outros quase nenhuma).
- **Isso confirma empiricamente a hipótese central da L2:** P_use ingênua é uma medida ingênua que superestima sistematicamente a potência útil real.

### P_use^op (protocolo de medição)
- **Razão média P_op/P_bruta = 0.884** → superestimativa de ~11.6% nos dados reais.
- 6 fluxos indispensáveis: biomassa, Q/B, dieta, EE, respiração, exportação.
- 5 modelos sem violações; 41 com "prejuízo" em alguns fluxos (esperado).

### Saturação (E2)
- **Correlação de Spearman(S, biomassa) = -0.4301** → S cai onde há dominância (previsão confirmada).
- **S(consumidor) = 0.0066 < S(produtor) = 0.0975** → saturação em consumidores confirmada.

### τ endógena (E3)
- **Racional converge em 8/10** (τ≈0.036); exponencial/potência estáveis em 9/10 (ρ<1).
- 1 modelo instável (780, ρ=69.14).
- Ponto fixo existe e é estável para a forma racional.

### Lumpability/ΔHid (E4)
- **Lumpability forte violada em 45/46** (esperado — forte lumpability é rara).
- **ΔHid < 0 em 6/46** (agregação não termodinamicamente consistente).
- d_traj médio = 0.14 (diferença significativa entre dinâmica fina e agregada).

### Arquivos de resultados
- `dados/ecobase/fci_resultados.csv` — FCI para 46 modelos
- `dados/ecobase/puse_resultados.csv` — P_use para 46 modelos
- `dados/ecobase/a6_protocolo.csv` — P_use^op para 46 modelos
- `dados/ecobase/e2_saturacao_resultados.csv` — saturação S para 46 modelos
- `dados/ecobase/e3_tau_resultados.csv` — τ endógena para 44 modelos
- `dados/ecobase/e4_lump_resultados.csv` — lumpability/ΔHid para 46 modelos

### Arquivos de resultados
- `dados/ecobase/fci_resultados.csv` — FCI para 46 modelos
- `dados/ecobase/puse_resultados.csv` — P_use para 46 modelos
- `dados/ecobase/CATALOGO.md` — catálogo de 46 modelos
