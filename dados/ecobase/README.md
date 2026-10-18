# EcoBase — Modelos Ecológicos Reais (dados parseados)

> **Fonte:** http://ecobase.ecopath.org/ (Colleter et al. 2013, 2015)
> **Tipo:** modelos Ecopath with Ecosim (EwE) de ecossistemas aquáticos publicados na literatura.
> **Modelos coletados:** 35 (de 234 disponíveis com dados)
> **Grupos totais:** 1243
> **Entradas de dieta:** 11434
> **Última coleta:** 18/10/2026

---

## O que é um modelo EwE

Um modelo Ecopath descreve um ecossistema como uma rede de **grupos funcionais** (espécies ou guildas) com:
- **Biomassa** (B, g/m² ou t/km²)
- **Produção/ biomassa** (P/B, 1/ano)
- **Consumo/ biomassa** (Q/B, 1/ano)
- **Eficiência de produção** (EE = P/Q, adimensional)
- **Eficiência de crescimento** (GE = P/(P+R), adimensional)
- **Respiração** (R, g/m²/ano)
- **Matriz de dieta** (proporção de cada presa na dieta de cada predador)
- **Capturas** por frota (se houver pesca)

A partir desses dados, calculam-se:
- **Fluxos** F_ij = Q_i × (proporção de j na dieta de i)
- **FCI** (Finn Cycling Index) = (tr(N) − n)/tr(N), N = (I − G)⁻¹
- **Ascendência** A = TST × I (informação mútua)
- **TST** (Total System Throughput) = Σ F_ij
- **Exergia** Ex = Σ β_i × C_i

## Arquivos por modelo

Para cada modelo `<id>_<nome>`:
- `<id>_<nome>_metadata.json` — metadados (autor, referência, período, local, tipo de ecossistema, etc.)
- `<id>_<nome>_groups.csv` — dados por grupo (biomassa, P/B, Q/B, EE, GE, respiração, etc.)
- `<id>_<nome>_diet.csv` — matriz de dieta (predador, presa, proporção)

## Modelos coletados (resumo)

| # | Nome | Tipo | País | Grupos | Dieta |
|---|------|------|------|--------|-------|
| 2 | Alaska, Prince William Sound | bay/fjord | EUA | 19 | 76 |
| 239 | Central Gulf of California | continental shelf | México | 27 | 164 |
| 242 | Alto Golfo de California | continental shelf | México | 29 | 263 |
| 246 | Celestun | coastal lagoon | México | 16 | 78 |
| 247 | Celestun mangrove | coastal lagoon | México | 19 | 106 |
| 323 | Campeche | continental shelf | México | 19 | 105 |
| 403 | Western Channel | channel/strait | França/UK | 52 | 466 |
| 405 | Australia North West Shelf | continental shelf | Austrália | 37 | 361 |
| 417 | Baja California | continental shelf | México | 18 | 131 |
| 433 | BlackSea | open ocean | — | 7 | 15 |
| 434 | Black Sea | open ocean | — | 7 | 15 |
| 465 | Albatross Bay | continental shelf | Austrália | 99 | 1326 |
| 473 | Calvi Bay | bay/fjord | França | 27 | 184 |
| 486 | Cape Verde | continental shelf | Cabo Verde | 31 | 238 |
| 567 | Arachania | beach | Uruguai | 9 | 22 |
| 608 | Central Baltic Sea | continental shelf | — | 22 | 106 |
| 633 | Bay of Biscay | continental shelf | França | 37 | 480 |
| 637 | Central Chile | continental shelf | Chile | 21 | 75 |
| 655 | Canada, Grand Banks | continental shelf | Canadá | 31 | 301 |
| 682 | Bolinao Coral Reef | coastal lagoon | Filipinas | 26 | 118 |
| 728 | Barnegat Bay | estuary | EUA | 27 | 120 |
| 734 | Celtic Sea | continental shelf | França/UK/Irlanda | 48 | 508 |
| 735 | Celtic Sea | continental shelf | França/UK/Irlanda | 48 | 516 |
| 736 | Bay of Biscay | continental shelf | França | 43 | 367 |
| 737 | Bay of Biscay | continental shelf | França | 43 | 368 |
| 738 | Azores | open ocean | Portugal | 45 | 439 |
| 752 | Baie de Seine | estuary | França | 42 | 364 |
| 754 | Celtic Sea | open ocean | França | 54 | 744 |
| 760 | Aegean Sea | continental shelf | Grécia/Turquia | 44 | 341 |
| 766 | Cap de Creus MPA | coastal lagoon | Espanha | 67 | 749 |
| 768 | Apalachicola Bay | estuary | EUA | 54 | 602 |
| 773 | Carretas-Pereyra | coastal lagoon | México | 32 | 236 |
| 776 | Apalachicola Bay | estuary | EUA | 52 | 657 |
| 777 | Burrard Inlet | bay/fjord | Canadá | 52 | 350 |
| 780 | Bonifacio Straits | marine-coastal | França | 39 | 443 |

**Total:** 35 modelos, 1243 grupos, 11434 entradas de dieta.

## Como baixar mais modelos

A EcoBase tem 234 modelos com dados disponíveis. Para baixar mais:

```powershell
# Baixar um modelo específico (ex: modelo 100)
$url = "http://sirs.agrocampus-ouest.fr/EcoBase/php/webser/soap-client.php?no_model=100"
Invoke-WebRequest -Uri $url -OutFile "dados/ecobase/raw/model_100.txt" -UseBasicParsing
# Baixar output (dieta, capturas)
$url2 = "http://sirs.agrocampus-ouest.fr/EcoBase/php/webser/soap-client_output.php?no_model=100"
Invoke-WebRequest -Uri $url2 -OutFile "dados/ecobase/raw/model_100_output.txt" -UseBasicParsing
# Parsear
python dados/ecobase/parse_ecobase.py dados/ecobase/raw/model_100.txt dados/ecobase/parsed
```

Para baixar em lote, use o script de download (a criar) ou o padrão acima em um loop.

## Uso planejado no programa

| Experimento | Dado necessário | Modelos úteis |
|-------------|----------------|---------------|
| E1 (P_use) | Biomassa, fluxos, eficiência | Todos (validar P_use^op em redes reais) |
| E2 (saturação S) | Biomassa por espécie, fluxos | Todos (calcular S por subgrafo) |
| E3 (τ endógena) | Fluxos, biomassa | Modelos com ≥ 10 grupos |
| E4 (lumpability/ΔHid) | Redes finas × agregadas | Modelos com ≥ 20 grupos (para agregação significativa) |
| ENA (FCI, ascendência) | Fluxos F_ij | Todos |
| Eco-exergia | Biomassa × β_i | Todos (comparar métodos SWF vs C-value) |

## Citação

Ao usar estes dados, cite:
1. Colleter, M., Valls, A., Guitton, J., Morissette, L., Arreguín-Sánchez, F., Christensen, V., Gascuel, D., Pauly, D. (2013). EcoBase: a repository solution to gather and communicate information from EwE models. Fisheries Centre Research Report, 21(1).
2. Colleter, M., Valls, A., Guitton, J., Gascuel, D., Pauly, D., Christensen, V. (2015). Global overview of the applications of the Ecopath with Ecosim modeling approach using the EcoBase models repository. Ecological Modelling, 302: 42-53.
3. **A referência original de cada modelo usado** (campo `reference` nos metadados JSON).
