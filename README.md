[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000809-blue)](https://doi.org/10.82901/nemar.nm000809)

# fNIRS and demographic data for 3- to 9-month infants with congenital sensorineural hearing loss

Raw resting-state functional near-infrared spectroscopy (fNIRS) recordings acquired during sleep in infants aged 3 to 9 months, with congenital sensorineural hearing loss (SNHL) or typical development (TD). This is a BIDS-NIRS conversion of the public Dryad release cited below.

Version 1.0.27

## Source

- Dataset record: Dryad, DOI [10.5061/dryad.8kprr4z0t](https://doi.org/10.5061/dryad.8kprr4z0t), <https://datadryad.org/dataset/doi:10.5061/dryad.8kprr4z0t>. The converted release is the one published on 2025-09-25, which the Dryad API numbers as version 9.
- Licence: CC0-1.0, as stated by the Dryad record. See `LICENSE`.
- Associated paper: Science Advances (2025), DOI [10.1126/sciadv.adx1327](https://doi.org/10.1126/sciadv.adx1327). An earlier version is the eLife preprint, DOI [10.7554/eLife.88995.1](https://doi.org/10.7554/eLife.88995.1).

## Contents

- 110 subjects: 50 in group SNHL (`sub-hl*`) and 60 in group TD (`sub-td*`). There is one recording per subject and there are no sessions.
- 110 SNIRF recordings, 19.5069 hours in total. Every recording has 128 channels (64 source-detector pairs at 760 nm and 850 nm) sampled at 10 Hz.
- The signals are the raw light intensities of the source `.nirs` files. No filtering or resampling was applied in the conversion.
- The task label is `rest`: resting state during sleep. There are no event files or event markers.
- Subject labels are cohort-specific study codes. `participants.tsv` gives the group of each subject.

## Acquisition and interpretation

The study used a continuous-wave NirSmart instrument (Hui Chuang, China) at 10 Hz. The probe covered frontal, temporal, parietal and occipital regions of both hemispheres following the 10-20 system. The paper describes 24 sources and 16 detectors. The released geometry lists 24 sources and 18 detectors. The optode tables give the two-dimensional probe layout in millimetres. These coordinates describe the probe holder.

The published paper reports 52 SNHL and 60 TD participants and two exclusions during analysis. The earlier preprint reports 55 SNHL and 60 TD participants. Counts here follow the Dryad files. Both archives restart their numbering, so the group prefixes distinguish different infants. No participants were matched across groups.

In 55 recordings at least one intensity sample is zero or negative. Check affected channels before taking logarithms for optical density. The conversion preserves those samples. The processing scripts are optional and their outputs are outside this raw dataset.

## Ethics

Liu et al., [Science Advances, Materials and Methods, Participants](https://pmc.ncbi.nlm.nih.gov/articles/PMC12525836/)

> Informed consent was obtained from infants’ parents, with experimental protocols (no. 2020-k-69) approved by the Institutional Review Board of Beijing Children’s Hospital, Capital Medical University and the Institutional Review Board of State Key Laboratory of Cognitive Neuroscience and Learning, Beijing Normal University.

## Conversion scope

All 50 recordings from `SNHL_nirs.zip` and all 60 from `TD_nirs.zip` were converted. The participant table contains only the BIDS label and group. Age and hearing measurements are not part of this copy.

## Directory layout

```text
sub-*/nirs/                SNIRF recordings and sidecars
code/                      conversion, processing and quality-check scripts and records
derivatives/neuralreport/  signal quality report
```

## Citation

Liu, Guangfang, et al. "fNIRS and demographic data for 3- to 9-month infants with congenital sensorineural hearing loss." Dryad, 2025. DOI: [10.5061/dryad.8kprr4z0t](https://doi.org/10.5061/dryad.8kprr4z0t).

## Channel Quality Notes

All 110 SNIRF recordings were audited for constant/zero, saturated, and partial-flat channels. 49 constant/zero channels, 32 channels saturated at ceiling/floor (>=50% of samples), and 36 partial-flat channels (117 total) were marked `status="bad"` with `status_description` in their respective `*_channels.tsv` tables.

**Channels with too little light.** A further 179 channel rows in 55 recordings are marked `bad`, with the reason in `status_description`: 40 are zero or negative in at least half of the samples, 89 are below 0.1% and 50 below 1% of the recording's typical channel intensity in most of the recording, without a heartbeat in two tests. In total, 296 of 14,080 channel rows are `bad`.

Another 29 channel rows are as weak but show a heartbeat, 20 of them only a faint one that runs in step with the bright channels. They stay `good`; check them before use: `sub-hl10` S7_D3 (760 and 850 nm); `sub-hl23` S9_D4 (760 and 850 nm); `sub-hl28` S23_D14 (850 nm); `sub-hl30` S7_D3 (760 and 850 nm); `sub-hl34` S7_D3 (760 and 850 nm); `sub-td8` S3_D2 (760 and 850 nm); `sub-td9` S1_D17 (850 nm); `sub-td14` S23_D14 (760 and 850 nm); `sub-td18` S10_D5 (850 nm); `sub-td20` S7_D3 (850 nm); `sub-td23` S9_D4 (760 and 850 nm), S9_D6 (760 and 850 nm); `sub-td24` S23_D16 (850 nm); `sub-td39` S7_D3 (850 nm); `sub-td40` S22_D15 (850 nm); `sub-td44` S23_D14 (760 and 850 nm), S23_D16 (760 and 850 nm); `sub-td56` S19_D11 (850 nm), S23_D15 (850 nm).

Typical intensity is the median over the channels of a recording. The heartbeat was searched between 1 and 2.5 Hz, which fits infants.
