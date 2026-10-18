# BioTIME — Séries Temporais de Biodiversidade (dados locais)

> **Fonte:** https://biotime.st-andrews.ac.uk/ (Dornelas et al. 2025, Global Ecol. Biogeogr.)
> **Tipo:** séries temporais de abundância/biomassa por espécie em locais monitorados.
> **Registros:** ~12 milhões (198 estudos, 3 realms: marinho, terrestre, dulcícola).
> **Licença:** varia por estudo (CC0, CC-BY, ODC-By, ODbL, PDDL). Consultar metadata.

---

## Arquivos locais

| Arquivo | Tamanho | Descrição |
|---------|---------|-----------|
| `raw/metadata.csv` | 2,43 MB | Metadados de todos os estudos (STUDY_ID, REALM, CLIMATE, LATITUDE, LONGITUDE, HABITAT, BIOME, TAXA, START_YEAR, END_YEAR, etc.) |
| `raw/raw_data.zip` | 183,75 MB | Arquivo ZIP com o CSV bruto (1,46 GB descompactado, ~12M registros) |
| `raw/extracted/biotime_v2_rawdata_2025.csv` | 1,46 GB | CSV bruto descompactado (não versionado no git — muito grande) |

## Como usar

```python
import csv

# Ler metadados (estudos)
with open('dados/biotime/raw/metadata.csv') as f:
    studies = list(csv.DictReader(f))
print(f"Total estudos: {len(studies)}")

# Filtrar por realm e taxa
terrestrial = [s for s in studies if s['REALM'] == 'Terrestrial']
print(f"Estudos terrestres: {len(terrestrial)}")

# Ler dados brutos (amostra)
with open('dados/biotime/raw/extracted/biotime_v2_rawdata_2025.csv') as f:
    reader = csv.DictReader(f)
    for i, row in enumerate(reader):
        if i < 5:
            print(row['STUDY_ID'], row['valid_name'], row['ABUNDANCE'], row['BIOMASS'], row['YEAR'])
        if i > 100000:
            break
```

## Uso planejado no programa

| Questão | Uso dos dados BioTIME |
|---------|----------------------|
| Q14 (monotonicidade) | Séries temporais de biomassa/abundância por local → testar dA/dt > 0, dTST/dt > 0, dEx/dt > 0 |
| Q1 (P_use) | Biomassa por espécie em séries temporais → calcular P_use ao longo do tempo |
| L5 (ancoragem empírica) | Dados reais para calibrar e validar modelos |

## Como baixar novamente

```powershell
$url = "http://biotime.st-andrews.ac.uk/dl_request.php?dl=raw_csv"
Invoke-WebRequest -Uri $url -OutFile "dados/biotime/raw/raw_data.zip" -UseBasicParsing -TimeoutSec 600
Expand-Archive -Path "dados/biotime/raw/raw_data.zip" -DestinationPath "dados/biotime/raw/extracted" -Force
```

## Citação

Dornelas, M., Antão, L.H., Bates, A.E., Brambilla, V., Chase, J.M., Chow, C.F.Y., Fontrodona-Eslava, A., Magurran, A.E., Martins, I.S., Moyes, F., Sagouis, A., et al. (2025). BioTIME 2.0: Expanding and Improving a Database of Biodiversity Time Series. Global Ecol. Biogeogr., 34(5): e70003. https://doi.org/10.1111/geb.70003

**E a citação do estudo individual** (campo STUDY_ID → tabela de citações no download).
