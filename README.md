# Single-IMU Placement and Overlap Analysis

![tests](https://github.com/EsraaAsker/single-imu-placement-analysis/actions/workflows/tests.yml/badge.svg)

One question drives this notebook: in the KneE-PAD squat data, the first error state (Error-1) overlaps Correct so heavily that a model cannot separate it. Can one IMU, or the fixed pair of sensors 3+6, carry a task that is actually observable from the signal?

The notebook is self-contained: it loads the official raw recordings, rebuilds the reference preprocessing, and produces the overlap diagnostics, the fold table and the sensor-count comparison in one run.

## What it does

1. **Label audit.** Loads all nine original classes and keeps their mapping intact, so nothing is relabelled to make a task easier.
2. **Reference segmentation.** 4-second windows, 0.25-second step for squat and extension, 0.5-second step for gait, zero padding for short files, 148.148 Hz, sensor pair 3+6, generic features only, with no feature names derived from the target.
3. **File-held-out evaluation.** All segments of one recording stay in the same fold. ExtraTrees with 500 trees, window probabilities averaged to one prediction per file, 20 deterministic folds.
4. **Two representations.** The segmented window pipeline against a whole-file pipeline that resamples each recording to a fixed length and extracts the same generic features. The metrics are compared descriptively, because the two representations are not the same input.
5. **Sensor-count comparison.** The same protocol run with a single sensor, the fixed pair, a four-IMU reference and all eight IMUs, to show what a second sensor adds for this task.
6. **Overlap figures.** Confusion matrices and class-overlap plots for the three-class audit and the final binary task.

The final binary task uses Squat Correct against Squat Error-2. Error-1 is tracked and excluded from that target only; it is never deleted from the data.

## Outputs

The notebook writes `kneepad_overlap_error1_results/` with the figures, the per-fold tables and `kneepad_sensor_configuration_summary.csv`, which is the authoritative table for the sensor-count comparison.

## Run

```bash
pip install -r requirements.txt
jupyter notebook src/KneE_PAD_Overlap_Error1_Final_SelfContained.ipynb
```

Set `DATASET_PATH` at the top of the first code cell to the local copy of the raw KneE-PAD dataset, then run all cells. `src/validate_overlap_notebook.py` checks that the notebook is internally consistent before you rely on its tables.

## Tests

```bash
python -m pytest -q
```

Five tests keep the notebook honest: it is valid JSON with code cells, it reads `DATASET_PATH` rather than a machine path, the validator parses, nothing hardcodes a home directory, and the README documents the protocol, the outputs and the run steps. CI runs them on every push.

The notebook is published without stored outputs, so the figures and tables appear when you run it.

## Caveats

- Sensor numbers are indices into the recording. Confirm the anatomical mapping in the official KneE-PAD metadata before reading a sensor as shin or thigh.
- Published single-IMU studies appear in the notebook as literature context only. Their data are never used for training and their numbers are never pooled with KneE-PAD numbers, because cohorts, labels, hardware and validation differ.
