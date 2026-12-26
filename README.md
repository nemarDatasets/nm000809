# fNIRS and demographic data for 3- to 9-month infants with congenital sensorineural hearing loss

Resting-state functional near-infrared spectroscopy (fNIRS) recordings acquired during sleep in infants aged 3 to 9 months, with congenital sensorineural hearing loss (SNHL) or typical development (TD). This is a BIDS-NIRS conversion of the public Dryad release cited below.

Version 1.0.21

## Source

- Dataset record: Dryad, DOI [10.5061/dryad.8kprr4z0t](https://doi.org/10.5061/dryad.8kprr4z0t), <https://datadryad.org/dataset/doi:10.5061/dryad.8kprr4z0t>. The converted release is the one published on 2025-09-25, which the Dryad API numbers as version 9.
- Licence: CC0-1.0, as stated by the Dryad record. See `LICENSE`.
- Associated paper: Science Advances (2025), DOI [10.1126/sciadv.adx1327](https://doi.org/10.1126/sciadv.adx1327). An earlier version is the eLife preprint, DOI [10.7554/eLife.88995.1](https://doi.org/10.7554/eLife.88995.1).

## Contents

- 110 subjects: 50 in group SNHL (`sub-hl*`) and 60 in group TD (`sub-td*`). There is one recording per subject and there are no sessions.
- 110 SNIRF recordings, 19.5 hours in total. Every recording has 128 channels (64 source-detector pairs at 760 nm and 850 nm) sampled at 10 Hz.
- The signals are the raw light intensities of the source `.nirs` files. No filtering or resampling was applied in the conversion.
- The task label is `rest`: resting state during sleep. There are no event files or event markers.
- Subject labels keep the codes of the Dryad release. `participants.tsv` gives the group of each subject.

## Acquisition

Device: NirSmart (Huichuang, China), continuous wave. The eLife preprint describes a probe placed following the 10-20 system that covers frontal, temporal, parietal and occipital areas of both hemispheres.

Two values in the preprint differ from the released files. The files are kept as released:

- The preprint reports 55 SNHL infants; the release holds 50. Both have 60 TD infants.
- The preprint reports 16 detectors; the probe geometry in the files lists 18. Both have 24 sources and 64 source-detector pairs.

## Ethics

The eLife preprint of the study states: "Informed consent was obtained from infants’ parents, with experimental protocols approved by the Institutional Review Board of Beijing Children’s Hospital, Capital Medical University and the Institutional Review Board of State Key Laboratory of Cognitive Neuroscience and Learning, Beijing Normal University."

## Not included

The source archives (`SNHL_nirs.zip`, `TD_nirs.zip`), `sub_info.xlsx` (group, ID, age and auditory brainstem response threshold), the reader script `read_nirs.py` and four software screenshots are not part of this version. They are available from the Dryad record. Earlier commits of this repository list these files.

## Directory layout

```text
sub-*/nirs/                SNIRF recordings and sidecars
code/                      conversion, processing and quality-check scripts and records
derivatives/neuralreport/  signal quality report
```

## Citation

Liu, Guangfang, et al. "fNIRS and demographic data for 3- to 9-month infants with congenital sensorineural hearing loss." Dryad, 2025. DOI: [10.5061/dryad.8kprr4z0t](https://doi.org/10.5061/dryad.8kprr4z0t).
