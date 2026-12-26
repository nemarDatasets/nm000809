# fNIRS and demographic data for 3- to 9-month infants with congenital sensorineural hearing loss

Raw resting-state functional near-infrared spectroscopy (fNIRS) recordings acquired during sleep in infants aged 3 to 9 months, with congenital sensorineural hearing loss (SNHL) or typical development (TD). This is a BIDS-NIRS conversion of the public Dryad release cited below.

Version 1.0.26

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

All 50 recordings from `SNHL_nirs.zip` and all 60 from `TD_nirs.zip` were converted. The participant table contains only the BIDS label and group. The workbook `sub_info.xlsx` and its age and auditory brainstem response measurements are omitted.

Earlier commits contain the original archives, four Dryad images, three quality-control plots, a workbook and a paper PDF. The current tree excludes those files and the archives’ macOS metadata. The Dryad images illustrate software, a signal plot and terminal output. Two show a coded example filename. The three quality-control plots summarize channel and signal quality. None of the seven images shows a participant face or name. The original Dryad README and reader script are available from the source record.

## Privacy and reuse

The current tree contains 110 SNIRF files. Earlier commits contain a further 110 SNIRF file pointers and a table linking source codes to BIDS labels. The table is absent from the current tree, but anyone with access to the full Git history can still retrieve it. The study codes remain linkable to the public source. The bundled converter no longer writes this table, and the enrichment script no longer copies it into the dataset.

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

**Channels with almost no light.** These tests do not find channels that recorded only noise. In a later measurement of all 14,080 channels, 200 channels in 61 recordings had a mean intensity below 0.1 and are still marked `good`; 189 of them showed no heartbeat. Examples confirmed one by one, all at 760 nm, are `S18_D10` and `S18_D12` in `sub-td4` and `S18_D12` in `sub-td12`.

The heartbeat was judged by the ratio of the mean spectral power at 1.5 to 3 Hz (90 to 180 beats per minute) to that at 3.5 to 4.9 Hz; a ratio below 2 counted as no heartbeat. This is a simple rule, not a standard, and the channel tables were not changed. Before analysis, check the mean intensity and the heartbeat of each channel, and do not rely on `status` alone.
