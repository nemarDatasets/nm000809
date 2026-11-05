# Review packet: dryad_10_5061_dryad_8kprr4z0t

- cid: dryad:10.5061/dryad.8kprr4z0t | family: homer_nirs | census format: nirs | device: unknown | licence: CC0-1.0 | census hours 19.51 | census participants 60
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/dryad_10_5061_dryad_8kprr4z0t/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/7c18783a3b/scripts/fnirs_bids (commit 7c18783a3b)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/7c18783a3b/scripts/fnirs_bids/configs/dryad_10_5061_dryad_8kprr4z0t.json

## Gate report
```json
{
 "id": "dryad_10_5061_dryad_8kprr4z0t",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 3191,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 2200,
   "warning:JSON_KEY_RECOMMENDED": 991
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 110,
  "ok": 110,
  "data_exact": 110,
  "n_times_ok": 110,
  "time_equal": 110,
  "mne_ok": 110
 },
 "events": {
  "expected": 0,
  "tsv": 0,
  "src_stim_rows": 0,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 555,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 555,
 "bytes": 762807725,
 "subjects": 110,
 "hours": 19.507,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format nirs; formats seen {'nirs': 110, 'duplicates_by_fingerprint': 0, 'added_from_listing': 0, 'listing_copies': 0}; selected 110; ok 110; fail 0; subjects 110 (census measured 60); hours 19.507; subject rules {'regex': 110}
- errors: 0
- first and last recordings (of 110):
  - {"bids": "sub-hl1/nirs/sub-hl1_task-rest_nirs.snirf", "n_times_src": 6195, "n_times_out": 6195, "n_ch_src": 128, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 0, "events_from": "reader_stim", "fs": 10.0, "duration_s": 619.5, "pos_dim": 0, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted", "optode positions without a stated unit in the source file are not converted"], "types": {"NIRSCWAMPLITUDE": 128}}
  - {"bids": "sub-hl2/nirs/sub-hl2_task-rest_nirs.snirf", "n_times_src": 6076, "n_times_out": 6076, "n_ch_src": 128, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 0, "events_from": "reader_stim", "fs": 10.0, "duration_s": 607.6, "pos_dim": 0, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted", "optode positions without a stated unit in the source file are not converted"], "types": {"NIRSCWAMPLITUDE": 128}}
  - {"bids": "sub-hl3/nirs/sub-hl3_task-rest_nirs.snirf", "n_times_src": 6241, "n_times_out": 6241, "n_ch_src": 128, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 0, "events_from": "reader_stim", "fs": 10.0, "duration_s": 624.1, "pos_dim": 0, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted", "optode positions without a stated unit in the source file are not converted"], "types": {"NIRSCWAMPLITUDE": 128}}
  - {"bids": "sub-td59/nirs/sub-td59_task-rest_nirs.snirf", "n_times_src": 6042, "n_times_out": 6042, "n_ch_src": 128, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 0, "events_from": "reader_stim", "fs": 10.0, "duration_s": 604.2, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted", "procResult (processed output) in the source is not converted"], "types": {"NIRSCWAMPLITUDE": 128}}
  - {"bids": "sub-td60/nirs/sub-td60_task-rest_nirs.snirf", "n_times_src": 6092, "n_times_out": 6092, "n_ch_src": 128, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 0, "events_from": "reader_stim", "fs": 10.0, "duration_s": 609.2, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted", "procResult (processed output) in the source is not converted"], "types": {"NIRSCWAMPLITUDE": 128}}
- aggregates over recordings: {'data_exact': 110, 'time_equal': 110, 'mne_ok': 110, 'optodes_differ_from_first_run': 0, 'pos_dim_0': 92, 'events_from_reader_stim': 110, 'pos_dim_2': 18}

## Tree (top level + first subject; tree total 555 files)
- .bidsignore
- .git
- .gitignore
- .nemar
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-hl1
- sub-hl10
- sub-hl11
- sub-hl12
- sub-hl13
- sub-hl14
- sub-hl15
- sub-hl16
- sub-hl17
- sub-hl18
- sub-hl19
- sub-hl2
- sub-hl20
- sub-hl21
- sub-hl22
- sub-hl23

## dataset_description.json
```
{
  "Name": "fNIRS and demographic data for 3- to 9-month infants with congenital sensorineural hearing loss",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC0-1.0",
  "Authors": [
    "Liu, Guangfang",
    "Zhou, Xin",
    "Hu, Zhenyan",
    "Liu, Yidi",
    "Huo, Endi",
    "Bortfeld, Heather",
    "Dong, Qi",
    "Chen, Chunhui",
    "Liu, Haihong",
    "Niu, Haijing"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.5061/dryad.8kprr4z0t",
    "https://datadryad.org/dataset/doi:10.5061/dryad.8kprr4z0t",
    "https://doi.org/10.1126/sciadv.adx1327"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "7c18783a3b",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.5061/dryad.8kprr4z0t",
      "URL": "https://datadryad.org/dataset/doi:10.5061/dryad.8kprr4z0t"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.1126/sciadv.adx1327)."
}

```
## participants.tsv
```
participant_id	group
sub-hl1	SNHL
sub-hl10	SNHL
sub-hl11	SNHL
sub-hl12	SNHL
sub-hl13	SNHL
sub-hl14	SNHL
sub-hl15	SNHL
sub-hl16	SNHL
sub-hl17	SNHL
sub-hl18	SNHL
sub-hl19	SNHL
sub-hl2	SNHL
sub-hl20	SNHL
sub-hl21	SNHL
sub-hl22	SNHL
sub-hl23	SNHL
sub-hl24	SNHL
sub-hl25	SNHL
sub-hl26	SNHL
sub-hl27	SNHL
sub-hl28	SNHL
sub-hl29	SNHL
sub-hl3	SNHL
sub-hl30	SNHL
sub-hl31	SNHL
sub-hl32	SNHL
sub-hl33	SNHL
sub-hl34	SNHL
sub-hl35	SNHL
sub-hl36	SNHL
sub-hl37	SNHL
sub-hl38	SNHL
sub-hl39	SNHL
sub-hl4	SNHL
sub-hl40	SNHL
sub-hl41	SNHL
sub-hl42	SNHL
sub-hl43	SNHL
sub-hl44	SNHL
sub-hl45	SNHL
sub-hl46	SNHL
sub-hl47	SNHL
sub-hl48	SNHL
sub-hl49	SNHL
sub-hl5	SNHL
sub-hl50	SNHL
sub-hl6	SNHL
sub-hl7	SNHL
sub-hl8	SNHL
sub-hl9	SNHL
sub-td1	TD
sub-td10	TD
sub-td11	TD
sub-td12	TD
sub-td13	TD
sub-td14	TD
sub-td15	TD
sub-td16	TD
sub-td17	TD
sub-td18	TD
sub-td19	TD
sub-td2	TD
sub-td20	TD
sub-td21	TD
sub-td22	TD
sub-td23	TD
sub-td24	TD
sub-td25	TD
sub-td26	TD
sub-td27	TD
sub-td28	TD
sub-td29	TD
sub-td3	TD
sub-td30	TD
sub-td31	TD
sub-td32	TD
sub-td33	TD
sub-td34	TD
sub-td35	TD
sub-td36	TD
sub-td37	TD
sub-td38	TD
sub-td39	TD
sub-td4	TD
sub-td40	TD
sub-td41	TD
sub-td42	TD
sub-td43	TD
sub-td44	TD
sub-td45	TD
sub-td46	TD
sub-td47	TD
sub-td48	TD
sub-td49	TD
sub-td5	TD
sub-td50	TD
sub-td51	TD
sub-td52	TD
sub-td53	TD
sub-td54	TD
sub-td55	TD
sub-td56	TD
sub-td57	TD
sub-td58	TD
sub-td59	TD
sub-td6	TD
sub-td60	TD
sub-td7	TD
sub-td8	TD
sub-td9	TD

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  },
  "group": {
    "Description": "Group as given in the source"
  }
}

```
## README
```
# fNIRS and demographic data for 3- to 9-month infants with congenital sensorineural hearing loss

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

Auditory exposure plays a crucial role in shaping brain development, but little is known about whether and how an initial lack of auditory exposure might disrupt the development of functional network lateralization. We addressed this issue by acquiring functional near infrared spectroscopy data [...]

## Source

- Repository: dryad (dryad:10.5061/dryad.8kprr4z0t)
- Dataset DOI: https://doi.org/10.5061/dryad.8kprr4z0t
- URL: https://datadryad.org/dataset/doi:10.5061/dryad.8kprr4z0t
- Creators (repository metadata): Liu, Guangfang; Zhou, Xin; Hu, Zhenyan; Liu, Yidi; Huo, Endi; Bortfeld, Heather; Dong, Qi; Chen, Chunhui; Liu, Haihong; Niu, Haijing
- Publication year: 2025
- Licence stated by the source: CC0-1.0 (https://creativecommons.org/publicdomain/zero/1.0/legalcode)
- Associated paper: doi:10.1126/sciadv.adx1327 (Developmental alterations in brain network asymmetry in 3- to 9-month infants with congenital sensorineural hearing loss) [paper link (confirmed, repo;reverse;title)]

## Contents of this copy

- Recordings converted: 110 of 110 selected (nirs files in the release); subjects: 110; total duration: 19.507 h.
- fNIRS recording files found by the census, by format: {'nirs': 110}. Only the nirs files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'png': 4, 'xlsx': 1, 'py': 1, 'ds_store': 1}. They stay available from the source repository.
- Tasks (BIDS task labels): rest.
- Wavelengths (census, nm): 760; 850.
- Signal type (census): Hb concentration (Homer procResult/dc); raw CW intensity (Homer .nirs d).
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 14080}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 110 converted subjects. Columns group come from the source participants.tsv or the recording file headers (110 subjects).
- Paper text on participants (scope as stated in the paper, which may cover a subgroup or a larger sample than this release): "Fifty-two congenital SNHL infants aged 3 to 9 months and 60 age- and gender-matched TD infants participated in this study."
- Paper text on age range (scope as stated in the paper, which may cover a subgroup or a larger sample than this release): "We addressed this issue by acquiring functional near-infrared spectroscopy data from infants aged 3 to 9 months with congenital sensorineural hearing loss (SNHL"
- Census value, population: clinical: hearing loss (source: metadata text).

## Conversion

- Homer .nirs files (MATLAB) were written to SNIRF 1.1: raw intensity `d` -> dataTimeSeries (dataType 1), `t` -> time, SD.MeasList -> measurementList, SD.Lambda -> wavelengths, SD.SrcPos/DetPos -> probe positions when non-zero, `s` onsets -> stim groups (CondNames when present). Durations are not stored in Homer `s`, so events.tsv duration is n/a.
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 110 of 110 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: Homer .nirs MATLAB v5; Homer .nirs MATLAB v7.3; aux channels in the source (.nirs aux) are not converted; optode positions without a stated unit in the source file are not converted; procResult (processed output) in the source is not converted.

## Optode positions

- Positions stored in the source files were kept as they are (dimensions seen: [0, 2]). The coordinate frame is not stated in the files, so coordsystem.json says Other.
- Census position class: (c) 2D layout only.

## Events

- 0 events over all runs.
- The fNIRS files of this release carry no event markers.

## Known gaps

- task label 'rest' from the associated paper (doi:10.1126/sciadv.adx1327, abstract: 'Resting-state fNIRS imaging data were acquired'); the source files carry no stimulus markers.
- sub_info.xlsx (group, age range in months, ABR threshold) is not merged into participants.tsv (xlsx table); group comes from the archive name.
- 8 SNHL files (sub05, sub12, sub22, sub27, sub29, sub34, sub35, sub37) are MATLAB v7.3 (HDF5) .nirs; the others MATLAB v5.
- all files store the same 2-D probe layout (SD.SrcPos/DetPos, z = 0); only the 18 files with SD.SpatialUnit keep it in optodes.tsv, the other 92 have n/a coordinates.
- source fields sigQua, ml (all files) and tIncMan, procInput, userdata, SD.MeasListAct/snr/sci (TD files) are not converted.


```
## sample sub-hl1/nirs/sub-hl1_task-rest_nirs.json
```
{
  "TaskName": "rest",
  "SamplingFrequency": 10.0,
  "NIRSChannelCount": 128,
  "NIRSSourceOptodeCount": 24,
  "NIRSDetectorOptodeCount": 18,
  "RecordingDuration": 619.5,
  "RecordingType": "continuous"
}

```
## sample sub-hl1/nirs/sub-hl1_task-rest_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 760	NIRSCWAMPLITUDE	S1	D1	760.0	n/a	good
S1_D17 760	NIRSCWAMPLITUDE	S1	D17	760.0	n/a	good
S2_D1 760	NIRSCWAMPLITUDE	S2	D1	760.0	n/a	good
S2_D2 760	NIRSCWAMPLITUDE	S2	D2	760.0	n/a	good
S2_D17 760	NIRSCWAMPLITUDE	S2	D17	760.0	n/a	good
S2_D18 760	NIRSCWAMPLITUDE	S2	D18	760.0	n/a	good
S3_D2 760	NIRSCWAMPLITUDE	S3	D2	760.0	n/a	good
S3_D18 760	NIRSCWAMPLITUDE	S3	D18	760.0	n/a	good
S4_D1 760	NIRSCWAMPLITUDE	S4	D1	760.0	n/a	good
S4_D3 760	NIRSCWAMPLITUDE	S4	D3	760.0	n/a	good
S5_D1 760	NIRSCWAMPLITUDE	S5	D1	760.0	n/a	good
S5_D2 760	NIRSCWAMPLITUDE	S5	D2	760.0	n/a	good
S5_D3 760	NIRSCWAMPLITUDE	S5	D3	760.0	n/a	good
S5_D4 760	NIRSCWAMPLITUDE	S5	D4	760.0	n/a	good
S6_D2 760	NIRSCWAMPLITUDE	S6	D2	760.0	n/a	good
S6_D4 760	NIRSCWAMPLITUDE	S6	D4	760.0	n/a	good
S7_D3 760	NIRSCWAMPLITUDE	S7	D3	760.0	n/a	good
S7_D5 760	NIRSCWAMPLITUDE	S7	D5	760.0	n/a	good
S8_D3 760	NIRSCWAMPLITUDE	S8	D3	760.0	n/a	good
S8_D4 760	NIRSCWAMPLITUDE	S8	D4	760.0	n/a	good
S8_D5 760	NIRSCWAMPLITUDE	S8	D5	760.0	n/a	good
S8_D6 760	NIRSCWAMPLITUDE	S8	D6	760.0	n/a	good
S9_D4 760	NIRSCWAMPLITUDE	S9	D4	760.0	n/a	good
S9_D6 760	NIRSCWAMPLITUDE	S9	D6	760.0	n/a	good
S10_D5 760	NIRSCWAMPLITUDE	S10	D5	760.0	n/a	good
S10_D7 760	NIRSCWAMPLITUDE	S10	D7	760.0	n/a	good
S11_D5 760	NIRSCWAMPLITUDE	S11	D5	760.0	n/a	good
S11_D6 760	NIRSCWAMPLITUDE	S11	D6	760.0	n/a	good
S11_D7 760	NIRSCWAMPLITUDE	S11	D7	760.0	n/a	good
S11_D8 760	NIRSCWAMPLITUDE	S11	D8	760.0	n/a	good
S12_D6 760	N
```
## sample sub-hl1/nirs/sub-hl1_task-rest_events.tsv
```

```
## sample sub-hl1/nirs/sub-hl1_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	n/a	n/a	n/a	n/a	n/a	n/a
S2	source	n/a	n/a	n/a	n/a	n/a	n/a
S3	source	n/a	n/a	n/a	n/a	n/a	n/a
S4	source	n/a	n/a	n/a	n/a	n/a	n/a
S5	source	n/a	n/a	n/a	n/a	n/a	n/a
S6	source	n/a	n/a	n/a	n/a	n/a	n/a
S7	source	n/a	n/a	n/a	n/a	n/a	n/a
S8	source	n/a	n/a	n/a	n/a	n/a	n/a
S9	source	n/a	n/a	n/a	n/a	n/a	n/a
S10	source	n/a	n/a	n/a	n/a	n/a	n/a
S11	source	n/a	n/a	n/a	n/a	n/a	n/a
S12	source	n/a	n/a	n/a	n/a	n/a	n/a
S13	source	n/a	n/a	n/a	n/a	n/a	n/a
S14	source	n/a	n/a	n/a	n/a	n/a	n/a
S15	source	n/a	n/a	n/a	n/a	n/a	n/a
S16	source	n/a	n/a	n/a	n/a	n/a	n/a
S17	source	n/a	n/a	n/a	n/a	n/a	n/a
S18	source	n/a	n/a	n/a	n/a	n/a	n/a
S19	source	n/a	n/a	n/a	n/a	n/a	n/a
S20	source	n/a	n/a	n/a	n/a	n/a	n/a
S21	source	n/a	n/a	n/a	n/a	n/a	n/a
S22	source	n/a	n/a	n/a	n/a	n/a	n/a
S23	source	n/a	n/a	n/a	n/a	n/a	n/a
S24	source	n/a	n/a	n/a	n/a	n/a	n/a
D1	detector	n/a	n/a	n/a	n/a	n/a	n/a
D2	detector	n/a	n/a	n/a	n/a	n/a	n/a
D3	detector	n/a	n/a	n/a	n/a	n/a	n/a
D4	detector	n/a	n/a	n/a	n/a	n/a	n/a
D5	detector	n/a	n/a	n/a	n/a	n/a	n/a
D6	detector	n/a	n/a	n/a	n/a	n/a	n/a
D7	detector	n/a	n/a	n/a	n/a	n/a	n/a
D8	detector	n/a	n/a	n/a	n/a	n/a	n/a
D9	detector	n/a	n/a	n/a	n/a	n/a	n/a
D10	detector	n/a	n/a	n/a	n/a	n/a	n/a
D11	detector	n/a	n/a	n/a	n/a	n/a	n/a
D12	detector	n/a	n/a	n/a	n/a	n/a	n/a
D13	detector	n/a	n/a	n/a	n/a	n/a	n/a
D14	detector	n/a	n/a	n/a	n/a	n/a	n/a
D15	detector	n/a	n/a	n/a	n/a	n/a	n/a
D16	detector	n/a	n/a	n/a	n/a	n/a	n/a
D17	detector	n/a	n/a	n/a	n/a	n/a	n/a

```
## sample sub-hl1/nirs/sub-hl1_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "The source file stores no optode positions; optodes.tsv coordinates are n/a."
}

```
