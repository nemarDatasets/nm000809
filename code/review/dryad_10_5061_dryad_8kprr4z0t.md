VERDICT: FIX

# QA review: dryad_10_5061_dryad_8kprr4z0t (lane 7, rv_02, 2026-11-05)

## Summary
Homer .nirs (MATLAB v5/v7.3) to SNIRF, 110 recordings, 110 infants (SNHL 50 + TD 60, IDs restart per group, hence the hl/td prefixes).
The data path is correct: raw intensity `d` (dataType 1), 128 channels = 64 pairs x 760/850 nm from SD.MeasList/SD.Lambda, fs 10 Hz,
no stimuli in the source (`s` is all zero, checked). Gates pass. One P1 needs a config fix: the paper states the data are resting state, but the task label is `unknown`.
The P2 items are about how optode positions are described and about demographics that were not merged.

## Findings

### P1-1 Task label `unknown` although the associated paper states resting-state recordings
- Evidence: all files `*_task-unknown_*`, TaskName "unknown", gate warning "task label unknown". Paper doi:10.1126/sciadv.adx1327
  abstract (OpenAlex): "Resting-state fNIRS imaging data were acquired to construct hemispheric cerebral networks". The release README
  points to FC-NIRS (functional connectivity toolbox), and the source `s` has no stimulus markers, which fits resting state.
- Fix (config): `"task": "rest"`. Add a README line saying the label comes from the paper (see PROPOSED_CONFIG known_gaps).

### P2-1 Optode position text is false for 92 of 110 recordings
- Evidence: every source file has the same 2-D SD.SrcPos/DetPos layout. Checked SNHL sub01 and TD sub60: z = 0, and the first rows are identical.
  Only 18 files (TD) carry SD.SpatialUnit and were written with positions (pos_dim_2: 18). The other 92 were dropped
  ("optode positions without a stated unit ... are not converted"). Their coordsystem.json says "The source file stores no optode positions"
  (e.g. sub-hl1_coordsystem.json), and README "Optode positions" says "Positions stored in the source files were kept as they are". Both are untrue for those files.
  As a result, the probe description differs between subjects of the same montage.
- Fix: NEEDS_CODE. When positions exist but have no unit, coordsystem should say "positions present in source without unit; not converted".
  Alternatively, write the 2-D layout for all files consistently. Since these are layout coordinates, the unit is not physical. The census
  finds 3-unit spacing, which would mean an implausible 3 mm source-detector distance, so do not set length_unit = mm.
  The README sentence should report both cases with their counts.

### P2-2 sub_info.xlsx demographics (age range in months, ABR threshold) not in participants.tsv
- Evidence: sub_info.xlsx has 110 rows (TD 60, SNHL 50) with columns group, ID (subNN), age, ABR. These are non-identifying ranges and thresholds. Listed as a known gap.
- Fix: NEEDS_CODE (participants_csv reads CSV only; add xlsx support, keyed by group + ID to map to hl/td labels). Not blocking.

### P3-1 Source quality / processing fields not mentioned
- Evidence: the source has `sigQua` and `ml` in all files. TD files add `tIncMan`, `procResult`, `procInput`, `userdata` and SD.MeasListAct/snr/sci.
  The README mentions only aux and procResult. MeasListAct (channel active flags) could feed channels.tsv `status`.
- Fix: list these fields in known_gaps (config). Optionally map MeasListAct to status (code).

## Checks performed
- Read packet, gate_report, convert/gate logs, config (snapshot c23d9f42a1), census row, release README.md, sub_info.xlsx.
- Source read (scipy): SNHL_nirs/sub01 and TD_nirs/sub60. d (6195x128 / 6092x128), t step 0.1 s, `s` nonzero count 0, Lambda [760 850],
  MeasList last rows (24,14/16, wl 2), SrcPos 2-D.
- BIDS: channels.tsv 128 rows, optodes 42 rows (24 S + 18 D), sub-td60 optodes 2-D with z n/a; participants 110 with group; one SNIRF metaDataTags
  (MeasurementDate unknown, SubjectID hl1). privacy.json 0 findings; subject labels are group + number, so no source names leak.
- Gate capability: round trip compares the output with an independent re-read of the source; events = 0 is consistent with `s` all zero.
- Subject grouping: 50 + 60 = 110 matches sub_info.xlsx. Census "60" is the TD folder only. The paper reports 55 SNHL (abstract) / 52 (methods), more than in the release; the README quotes this as paper text.

## Not covered
- The 8 v7.3 files were not opened individually. Not every subject was compared; the round-trip gate covers this.
- The paper methods (sleep state, recording duration) were not read beyond the abstract.

## PROPOSED_CONFIG
```json
{
 "formats": ["nirs"],
 "subject_regex": "^(?:SNHL|TD)_nirs/sub0*(\\d+)\\.nirs$",
 "subject_prefix_map": {
  "^SNHL_nirs\\.zip!": "hl",
  "^TD_nirs\\.zip!": "td"
 },
 "group_regex": "^(SNHL|TD)_nirs/",
 "task": "rest",
 "subjects_expected": 110,
 "subjects_evidence": "sub_info.xlsx (release): 110 rows, group SNHL 50 + TD 60, 'ID: A numerical identifier assigned to each infant' (IDs restart per group); README: 'infants with congenital SNHL and age-matched typically developing (TD) controls'. SNHL_nirs/subNN and TD_nirs/subNN with the same NN are different infants (SNHL_nirs.zip 50 files, TD_nirs.zip 60 files).",
 "known_gaps": [
  "task label 'rest' from the associated paper (doi:10.1126/sciadv.adx1327, abstract: 'Resting-state fNIRS imaging data were acquired'); the source files carry no stimulus markers",
  "sub_info.xlsx (group, age range in months, ABR threshold) is not merged into participants.tsv (xlsx table); group comes from the archive name",
  "8 SNHL files (sub05, sub12, sub22, sub27, sub29, sub34, sub35, sub37) are MATLAB v7.3 (HDF5) .nirs; the others MATLAB v5",
  "all files store the same 2-D probe layout (SD.SrcPos/DetPos, z = 0); only the 18 files with SD.SpatialUnit keep it in optodes.tsv, the other 92 have n/a coordinates",
  "source fields sigQua, ml (all files) and tIncMan, procInput, userdata, SD.MeasListAct/snr/sci (TD files) are not converted"
 ]
}
```
