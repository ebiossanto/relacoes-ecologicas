# 04 — Repositórios e ferramentas

> **Documento 04** · 18/10/2026 · biblio-profundo. **Status verificado via API (GitHub/CRAN/PyPI) e web em 18/10/2026.** IDs → `07-FONTES.md`.

## 1. Verificados e utilizáveis

| ID | Recurso | URL | Status (18/10/2026) | Licença | Relevância para o programa |
|---|---|---|---|---|---|
| [G01] | **enaR** — Ecological Network Analysis in R (Borrett et al. 2014 [N33]) | https://github.com/SEELab/enaR · docs: https://seelab.github.io/enaR/ | **Ativo** (último push 2025-10-11; 26★; 24 issues abertas) | nenhuma declarada no GitHub (**conferir antes de redistribuir**) | pipeline pronto de {TST, A, C, Φ, FCI…} + conjuntos de exemplo → L5-M2; inclui dataset de testes para validar o pipeline contra valores publicados |
| [G02] | enaR no CRAN (**arquivado**) | https://cran.r-project.org/package=enaR | **Removido do CRAN em 2020-03-07** (check problems não corrigidas); espelho em github.com/cran/enaR (2017) | — | instalar **do GitHub**, não do CRAN; documentar versão no hash de reprodutibilidade |
| [G03] | **Rpath** — implementação R de Ecopath with Ecosim (NOAA-EDAB) | https://github.com/NOAA-EDAB/Rpath | **Muito ativo** (push 2026-10-15; 43★) | "Other/NOASSERTION" (**conferir**) | construir/ler modelos Ecopath → matrizes de fluxo $T_{ij}$ para $P_{use}$ e índices (mitigação de risco da L2/L5) |
| [G04] | **EcoState** — extensão state-space do EwE (Thorson, NOAA) | https://github.com/James-Thorson-NOAA/ecostate | Ativo (push 2026-07-26; 13★) | não declarada | série temporal com incerteza → Q14/Q16 (estimar $\rho^\star(\sigma)$) |
| [G05] | **CEFI-GoMCLIM-DataSynth** — dados+código do modelo EwE do Golfo do México | https://github.com/SEFSC/CEFI-GoMCLIM-DataSynth | Ativo (push 2025-02-10) | "Other" | **rede real com fronteira documentada** → L5-M1 (meta: ≥10 redes) |
| [G06] | **ENA_analysis_to_Ecopath** — enaR aplicado a Ecopath (Baía de Baffin Oeste; Bentley et al. 2019) | https://github.com/sjppedro/ENA_analysis_to_Ecopath | Ativo (push 2023-02-27) | **CC0-1.0** | template pronto de ponte Ecopath→ENA; copiar o protocolo |
| [G07] | **energese** — camadas ggplot2 para a linguagem de sistemas de energia de H.T. Odum | https://github.com/ericscheier/energese | Recente (criado 2026-09; 0★; Pre-Alpha) | "Other/NOASSERTION" | diagramas de energia dos modelos do programa; **imaturo** — usar só para visualização |
| [G08] | **Ecopath with Ecosim (EwE)** — software oficial + livros-texto/guia | https://ecopath.org/ · https://pressbooks.bccampus.ca/ewemodel/ · https://pressbooks.bccampus.ca/eweguide/ | **Site ativo**; EwE 6.6.8 (2022), 6.7 em teste; cursos 2026 em Barcelona | grátis com licenças profissionais para certos usos | fonte primária de modelos e protocolos; livros-texto (2024) são referência de estado da arte |
| [G09] | **Ecobase** — repositório de modelos EwE | http://ecobase.ecopath.org | **Não aberto nesta rodada** (link oficial de ecopath.org) | a verificar | candidato principal ao banco de ≥10 redes com fronteiras documentadas (L5-M1) |
| [G15] | `P03_verificacao_compendio.py` + `P04_saida_...txt` (interno) | raiz do projeto | 30 verificações, zero falhas, Python puro | interno | baseline de reprodutibilidade; estender em L2-M2 |
| [G16] | `organistica fisiologica/prototipo_operador.py` (interno) | pasta do dossiê ORE-F | sem dependências | interno | protótipo de L4; matricular contra os 4 baselines |

## 2. Buscas negativas (importante: não inventar)

| ID | Busca | O que se verificou | Conclusão |
|---|---|---|---|
| [G10] | **Web of Life** (web-of-life.org) — portal clássico de redes ecológicas | página retornou **placeholder em alemão** ("Hier entsteht gerade eine Website") | **indisponível em 18/10/2026** — não usar como fonte de dados neste momento |
| [G11] | **Mangal** (mangal.io) — base de interações ecológicas | fetch sem conteúdo retornável; repo github.com/mangal-lang/mangal → 404 | **status não confirmado**; se usar, arquivar cópia local com DOI/Zenodo |
| [G12] | pacote **emergy** (CRAN e PyPI) | `crandb.r-pkg.org/emergy` → 404; `pypi.org/pypi/emergy` → 404; GitHub topic:emergy → só "energese" [G07] | **não existe pacote consolidado de emergy** sob esse nome; a L3/L5 precisará implementar a álgebra de emergy internamente (referências formais: [E14, E15, E04]) |
| [G13] | **"Food Web Challenge"** | zero resultados em GitHub API, Zenodo API e Crossref (18/10/2026) | **não localizado** — tratar como nome não confirmado; substituto real: Ecopath/Ecobase [G08, G09] e enaR [G01] |
| [G14] | **BioTherm** | `pypi.org/pypi/biotherm` → 404; GitHub: "BioThermR" (cran/BioThermR) = processamento de **imagens térmicas em animais** — sem relação | **não localizado** como ferramenta de termodinâmica ecológica; não confundir com BioThermR |

## 3. Pistas práticas imediatas

1. **Instalar enaR do GitHub** (não do CRAN) e rodar o exemplo embutido: se reproduzir FCI/A publicados, o pipeline de L5-M2 está pronto antes de baixar dados externos.
2. **Baixar 3 modelos do Ecobase** com fronteira documentada e converter para `enaR` (seguindo o template CC0 de [G06]) — primeiro passo concreto de L5-M1.
3. **Verificar licenças** de Rpath/energese (NOASSERTION) antes de qualquer redistribuição — registrar decisão no registro de reprodutibilidade.
4. **Arquivar tudo com hash e data** (regra do P02 §5.6); repositórios vivos mudam (Web of Life já caiu — [G10] é o alerta).
5. Para emergy, escrever o módulo interno $Y=(I-B)^{-1}e$ com as regras **declaradas** (a disputa Tilley × Campbell & Lu está em [E08, E04]) — não existe atalho de pacote.
