# UVL models of the benchmark

The 1,611 UVL files of the UVLHub bulk download of 13 March 2026 (<https://www.uvlhub.io>), the
corpus of the correctness (RQ1) and performance (RQ2) studies. 1,538 of them are the analysable
models the paper reports on; the other 73 are kept so that `manifest.csv` is complete:
39 files that are byte-identical to an earlier one (`duplicate_of`) and 34 that were left out
for the reason given in `exclusion_reason` (composed with UVL `imports`, repeated feature names, or
a parse error).

They are shipped because UVLHub keeps changing (new datasets and new versions of existing ones), so
the exact snapshot cannot be downloaded from it again. The files are byte-for-byte those of the
bulk archive `uvlhub_bulk_2026_03_13.zip`: nothing was renamed, converted or fixed.

## Layout

`models/dataset_N/uvl/<file>.uvl`, as in the bulk archive. The `model_id` column of `manifest.csv`
is the path below `models/`. The `path` column is the path the scripts open, `.models/<model_id>`
(the scripts extract the archive into `.models/`). To run them on these files instead, link the
folder under that name from the root of the package or repository:

```bash
ln -s models .models
```

To check the files against the manifest:

```bash
python - <<'PY'
import csv, hashlib, pathlib
rows = list(csv.DictReader(open('manifest.csv')))   # prepared/manifest.csv in the git repository
bad = [r['model_id'] for r in rows
       if hashlib.sha256(pathlib.Path('models', r['model_id']).read_bytes()).hexdigest() != r['sha256']]
print(len(rows), 'files,', len(bad), 'mismatches')
PY
```

## Source, authorship and licence

The models belong to the authors of their UVLHub datasets, listed below. The folder
`dataset_N` is UVLHub dataset number `N`: its page is the DOI in the table (`https://www.uvlhub.io/doi/<DOI>/`)
and its citation is at `https://www.uvlhub.io/datasets/N/cite/bibtex`. Every one of the
40 datasets is published on UVLHub under the **CC BY 4.0** licence, which allows
redistribution with attribution; please cite the datasets you use by their DOI. The bulk
archive itself carries no licence or attribution file; the titles, authors, DOIs and licences
below were read from the UVLHub dataset pages on 20 December 2026. A dataset may have changed on
UVLHub since the snapshot (for instance, `dataset_42` has 6 files in the snapshot and 7 on
UVLHub today); the SHA-256 in `manifest.csv` identifies the files used here.

| Folder | UVLHub id | Title | Authors | Year | DOI | Files | Analysable |
|---|---|---|---|---|---|---|---|
| `dataset_1` | 1 | Mobile Phone | Sundermann, Chico; Feichtinger, Kevin; Engelhardt, Dominik; Rabiser, Rick; Thüm, Thomas | 2024 | [10.5281/zenodo.12688188](https://doi.org/10.5281/zenodo.12688188) | 1 | 1 |
| `dataset_2` | 2 | DOPLER | Sundermann, Chico; Feichtinger, Kevin; Engelhardt, Dominik; Rabiser, Rick; Thüm, Thomas | 2024 | [10.5281/zenodo.12688333](https://doi.org/10.5281/zenodo.12688333) | 3 | 3 |
| `dataset_3` | 3 | BMD | Sundermann, Chico; Feichtinger, Kevin; Engelhardt, Dominik; Rabiser, Rick; Thüm, Thomas | 2024 | [10.5281/zenodo.12688521](https://doi.org/10.5281/zenodo.12688521) | 1 | 1 |
| `dataset_4` | 4 | Online Shop | Sundermann, Chico; Feichtinger, Kevin; Engelhardt, Dominik; Rabiser, Rick; Thüm, Thomas | 2024 | [10.5281/zenodo.12688811](https://doi.org/10.5281/zenodo.12688811) | 1 | 1 |
| `dataset_5` | 5 | BerkeleyDB | Sundermann, Chico; Feichtinger, Kevin; Engelhardt, Dominik; Rabiser, Rick; Thüm, Thomas | 2024 | [10.5281/zenodo.12689192](https://doi.org/10.5281/zenodo.12689192) | 1 | 1 |
| `dataset_6` | 6 | FinancialServices01 | Sundermann, Chico; Feichtinger, Kevin; Engelhardt, Dominik; Rabiser, Rick; Thüm, Thomas | 2024 | [10.5281/zenodo.12689351](https://doi.org/10.5281/zenodo.12689351) | 1 | 1 |
| `dataset_7` | 7 | Financial Services (Financial Services 01) | Sundermann, Chico; DiversoLab | 2024 | [10.5281/zenodo.12697259](https://doi.org/10.5281/zenodo.12697259) | 10 | 10 |
| `dataset_8` | 8 | Automotive02 | Sundermann, Chico; Feichtinger, Kevin; Engelhardt, Dominik; Rabiser, Rick; Thüm, Thomas | 2024 | [10.5281/zenodo.12697276](https://doi.org/10.5281/zenodo.12697276) | 1 | 1 |
| `dataset_9` | 9 | Automotive (Automotive02) | Sundermann, Chico; DiversoLab | 2024 | [10.5281/zenodo.12697292](https://doi.org/10.5281/zenodo.12697292) | 4 | 4 |
| `dataset_10` | 10 | Automotive01 | Sundermann, Chico; Feichtinger, Kevin; Engelhardt, Dominik; Rabiser, Rick; Thüm, Thomas | 2024 | [10.5281/zenodo.12697304](https://doi.org/10.5281/zenodo.12697304) | 1 | 1 |
| `dataset_11` | 11 | CDL | Sundermann, Chico; Feichtinger, Kevin; Engelhardt, Dominik; Rabiser, Rick; Thüm, Thomas | 2024 | [10.5281/zenodo.12697319](https://doi.org/10.5281/zenodo.12697319) | 116 | 116 |
| `dataset_12` | 12 | KConfig | Sundermann, Chico; Feichtinger, Kevin; Engelhardt, Dominik; Rabiser, Rick; Thüm, Thomas | 2024 | [10.5281/zenodo.12697351](https://doi.org/10.5281/zenodo.12697351) | 5 | 5 |
| `dataset_13` | 13 | BusyBox | Sundermann, Chico; Feichtinger, Kevin; Engelhardt, Dominik; Rabiser, Rick; Thüm, Thomas | 2024 | [10.5281/zenodo.12697371](https://doi.org/10.5281/zenodo.12697371) | 1 | 1 |
| `dataset_14` | 14 | Operating Systems (BusyBox) | Sundermann, Chico; DiversoLab | 2024 | [10.5281/zenodo.12697381](https://doi.org/10.5281/zenodo.12697381) | 37 | 35 |
| `dataset_15` | 15 | KConfig | Sundermann, Chico; Feichtinger, Kevin; Engelhardt, Dominik; Rabiser, Rick; Thüm, Thomas | 2024 | [10.5281/zenodo.12697397](https://doi.org/10.5281/zenodo.12697397) | 1 | 1 |
| `dataset_16` | 16 | Chat System | Romero-Organvidez, David; Galindo, José A.; Sundermann, Chico; Horcas, Jose-Miguel; Benavides, David | 2024 | [10.5281/zenodo.12697413](https://doi.org/10.5281/zenodo.12697413) | 1 | 1 |
| `dataset_17` | 17 | Mobile Phone | Sundermann, Chico; Feichtinger, Kevin; Engelhardt, Dominik; Rabiser, Rick; Thüm, Thomas | 2024 | [10.5281/zenodo.12697429](https://doi.org/10.5281/zenodo.12697429) | 1 | 1 |
| `dataset_18` | 18 | Online Shop | Sundermann, Chico; Feichtinger, Kevin; Engelhardt, Dominik; Rabiser, Rick; Thüm, Thomas | 2024 | [10.5281/zenodo.12697442](https://doi.org/10.5281/zenodo.12697442) | 1 | 1 |
| `dataset_19` | 19 | Radio Frequency Warner | Sundermann, Chico; Feichtinger, Kevin; Engelhardt, Dominik; Rabiser, Rick; Thüm, Thomas | 2024 | [10.5281/zenodo.12697454](https://doi.org/10.5281/zenodo.12697454) | 1 | 1 |
| `dataset_20` | 20 | Complete SPLOT dataset (more than 1000 models) | Romero-Organvidez, David; Galindo, José A.; Sundermann, Chico; Horcas, Jose-Miguel; Benavides, David | 2024 | [10.5281/zenodo.12697473](https://doi.org/10.5281/zenodo.12697473) | 1291 | 1264 |
| `dataset_42` | 42 | Data visualization guidance using a software product line approach | Romero-Organvidez, David | 2024 | [10.5281/zenodo.12697489](https://doi.org/10.5281/zenodo.12697489) | 6 | 5 |
| `dataset_43` | 43 | Feature modelling book | Benavides, David | 2024 | [10.5281/zenodo.12697505](https://doi.org/10.5281/zenodo.12697505) | 1 | 1 |
| `dataset_44` | 44 | Software Strategies | Olivero, Miguel; Mayo, Francisco José Dominguez; Benavides, David; Teniente, Ernest | 2025 | [10.5281/zenodo.12697511](https://doi.org/10.5281/zenodo.12697511) | 1 | 1 |
| `dataset_45` | 45 | Smart Governance Product Line | Muñoz-Hermoso, Salvador | 2024 | [10.5281/zenodo.12697539](https://doi.org/10.5281/zenodo.12697539) | 1 | 1 |
| `dataset_46` | 46 | Smartwatch SPL of Xiaomi Mi Band | Horcas, José Miguel; Burgueño, Lola; Kienzle, Jörg | 2024 | [10.5281/zenodo.13948318](https://doi.org/10.5281/zenodo.13948318) | 27 | 22 |
| `dataset_48` | 48 | Feature models used in the paper "Learning Constraint Orderings for Direct Diagnosis" | Uta, Mathias; Le, Viet-Man; Felfernig, Alexander; Helic, Denis | 2024 | [10.5281/zenodo.14288315](https://doi.org/10.5281/zenodo.14288315) | 4 | 4 |
| `dataset_49` | 49 | Feature models used in the paper "Conflict-Guided Data Synthesis for Diagnosis Space Learning" | Le, Viet-Man; Uta, Mathias; Tran, Thi Ngoc Trang; Felfernig, Alexander | 2024 | [10.5281/zenodo.14288417](https://doi.org/10.5281/zenodo.14288417) | 7 | 3 |
| `dataset_50` | 50 | Smart Governance Product Line | Anonymous | 2025 | [10.5281/zenodo.14827742](https://doi.org/10.5281/zenodo.14827742) | 1 | 0 |
| `dataset_51` | 51 | Smart Governance Product Line (Reduced) | Muñoz-Hermoso, Salvador | 2025 | [10.5281/zenodo.15123479](https://doi.org/10.5281/zenodo.15123479) | 1 | 1 |
| `dataset_52` | 52 | CDI AquaIA | Benitez, Francisco Sebastian; Galindo, José A.; Corell, Mireia; Domínguez-Mayo, F. J. | 2025 | [10.5281/zenodo.15969966](https://doi.org/10.5281/zenodo.15969966) | 1 | 1 |
| `dataset_53` | 53 | GitHub OSS Project Model | Ruiz, José Manuel Sánchez; González, Guillermo Ciria; González, Miguel Ángel Olivero; Mayo, Francisco José Domínguez; Cuevas, David Benavides | 2025 | [10.5281/zenodo.15970648](https://doi.org/10.5281/zenodo.15970648) | 1 | 1 |
| `dataset_54` | 54 | The Kubernetes variability model (manually synthesized) | Horcas, José Miguel; Amor, Mercedes; Fuentes, Lidia | 2025 | [10.5281/zenodo.17235415](https://doi.org/10.5281/zenodo.17235415) | 2 | 2 |
| `dataset_56` | 56 | Generalized Feature Trees (GFTs) | Horcas, José Miguel; Ballesteros, Joaquín; Pinto, Mónica; Fuentes, Lidia | 2025 | [10.5281/zenodo.17252231](https://doi.org/10.5281/zenodo.17252231) | 12 | 1 |
| `dataset_57` | 57 | Restaurant domain | Horcas, José Miguel; Pinto, Mónica; Fuentes, Lidia | 2025 | [10.5281/zenodo.17302643](https://doi.org/10.5281/zenodo.17302643) | 53 | 32 |
| `dataset_58` | 58 | Third Tutorial on UVL (SPLC 2025) | Horcas, José Miguel; Sundermann, Chico; Grave, Malte; Galindo, José Á.; Thüm, Thomas; Rabiser, Rick; Benavides, David | 2025 | [10.5281/zenodo.17308577](https://doi.org/10.5281/zenodo.17308577) | 3 | 2 |
| `dataset_61` | 61 | LLM-based Co-Evolution of Configurable Software Systems (UVL) | Zine, Nada; Quinton, Clément; Rouvoy, Romain | 2025 | [10.5281/zenodo.17396102](https://doi.org/10.5281/zenodo.17396102) | 7 | 7 |
| `dataset_70` | 70 | Agile Strategies - Feature Model | Anonymous | 2025 | [10.5281/zenodo.17648534](https://doi.org/10.5281/zenodo.17648534) | 1 | 1 |
| `dataset_72` | 72 | An Instrument for Measuring Variability Thinking | Anonymous | 2025 | [10.5281/zenodo.17910370](https://doi.org/10.5281/zenodo.17910370) | 1 | 1 |
| `dataset_73` | 73 | Dashboard product line | Vázquez-Ingelmo, Andrea; García-Peñalvo, Francisco José; Therón, Roberto; Filvà, Daniel Amo; Escudero, David Fonseca | 2026 | [10.5281/zenodo.18387757](https://doi.org/10.5281/zenodo.18387757) | 1 | 1 |
| `dataset_74` | 74 | Sample SPLENT app | Organvídez, David Romero | 2026 | [10.5281/zenodo.18873372](https://doi.org/10.5281/zenodo.18873372) | 1 | 1 |
| **Total** | | | | | | **1,611** | **1,538** |
