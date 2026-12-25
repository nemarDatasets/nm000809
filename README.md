# fNIRS and demographic data for 3- to 9-month infants with congenital sensorineural hearing loss

The original source files (sourcedata/) are not part of this NEMAR copy: they were removed on 2026-12-25. Statements below about sourcedata/ describe earlier versions.

Version 1.0.20

NEMAR dataset nm000809: resting-state fNIRS recordings during sleep in infants with and without congenital sensorineural hearing loss. The source release is Dryad DOI [10.5061/dryad.8kprr4z0t](https://doi.org/10.5061/dryad.8kprr4z0t), distributed under CC0-1.0. Please cite the source release and the associated paper, DOI [10.1126/sciadv.adx1327](https://doi.org/10.1126/sciadv.adx1327).

## Verified contents

- 110 subjects (`sub-*`), with no session directories (`ses-*`); 110 SNIRF recordings.
- Every recording has 128 channels and a 10.0 Hz sampling rate, as verified from all `*_channels.tsv` and `*_nirs.json` files.
- The task label is `rest`; the recordings contain no event files or event markers.
- Subject identifiers are coded BIDS labels. No direct identifiers or participant/acquisition dates are retained in this release.

## Sourcedata

The exact nine files under `sourcedata/` are documented in `sourcedata/README`. The retained Dryad subset contains the source README, `read_nirs.py`, and manifest/exclusion metadata, plus the source licence, a subject-code map, and a plain-text paper extract with its licence statement. The two original archives (`SNHL_nirs.zip`, `TD_nirs.zip`), four PNG images (`FC_NIRS_main.png`, `FC_NIRS_preprocessing.png`, `signal_plot.png`, `terminal_log.png`), and `sub_info.xlsx` are intentionally omitted. The included paper extract contains publication/administrative dates; participant and acquisition dates were checked and are absent from the retained sourcedata.

## Directory layout

```text
dataset_description.json  participants.json  LICENSE  CHANGES  README.md
sub-*/nirs/               BIDS SNIRF recordings and sidecars
sourcedata/               nine retained source/provenance files
code/                     conversion, processing, QC, and review materials
derivatives/neuralreport/ generated quality report
```

## Citation

Liu, Guangfang, et al. “fNIRS and demographic data for 3- to 9-month infants with congenital sensorineural hearing loss.” Dryad, 2025. DOI: [10.5061/dryad.8kprr4z0t](https://doi.org/10.5061/dryad.8kprr4z0t).
