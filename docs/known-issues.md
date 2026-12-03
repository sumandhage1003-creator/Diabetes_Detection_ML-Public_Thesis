# Known issues in the current notebooks

Found by reading the notebooks' code and saved outputs (repo commit `9f64d5a`) and the
thesis PDF. Nothing here has been re-run: the dataset is not in the repository. Each item
says what to check before trusting or reusing a number. Any plan that touches an affected
notebook or result must say how it handles the item.

## Reproducibility

- **K1. Data is not in the repo.** Notebooks expect `Data\Conjuctiva\`,
  `Data\Iris - Small\` and `Data\IrisCrop\` (each with `diabetic/` and `non_diabetic/`),
  plus `Iris.csv` and `Conjunctiva.csv` in the working directory. Paths are Windows-style
  (`"Data\\Iris - Small\\"`) and break on macOS/Linux.
- **K2. Hidden state / out-of-order execution.** Saved execution counts jump around
  (e.g. 1 → 50 → 20 in the combined notebook). Restart-and-run-all has never been shown to
  reproduce the saved outputs.
- **K3. Undefined variables.** `Diabetes Conjuctiva+Iris-Features Final.ipynb`, cell
  "10-FOLD SVM", uses `X` and `Y`, which are never defined in that notebook. Its saved
  output has no accuracy.
- **K4. Stale outputs.** In `Diabetes Iris Final-Thres+Clahe.ipynb`, the Decision Tree and
  KNN cells print `confusion_matrix(y_test, y_pred)` with a `y_pred` from an earlier cell,
  not their own predictions.
- **K5. Unseeded splits.** Every `train_test_split` lacks `random_state`, so single-split
  numbers change from run to run.
- **K6. No pinned environment.** Original runs: Windows, Anaconda, Python 3.9.13,
  scikit-learn ~1.1, opencv 4.7–4.8, numpy 1.21. `DataFrame.append` is used, which was
  removed in pandas 2.0. Unused imports `keras_metrics` and `nltk` are in the iris notebook.
- **K7. Headless failures.** `preprocessing.ipynb` and `Histogram Equalization.ipynb` use
  `cv2.imshow`/`waitKey` and read `iris.png` / `IrisClahe.jpg`, which are not in the repo.

## Methodology (affects the reported numbers)

- **M1. Headline number not reproduced by shipped code.** The thesis and README report
  96.78% for polynomial SVM on combined iris + conjunctiva. The saved output in the
  combined notebook is 95.35% on one unseeded 85/15 split (86 test images). The thesis
  describes 10-fold CV for this experiment, but that cell fails (K3). The notebook that
  produced 96.78% is not identified.
- **M2. Image-level, not subject-level, splitting.** All splits are over images. If a
  person contributed more than one image (both eyes, repeat captures), the same person can
  be in train and test. No subject IDs exist in the code.
- **M3. "Combined" pairs images by position, not by patient.** The combined experiment
  concatenates conjunctiva image *i* with iris image *i* after the same shuffle. Labels line
  up only because both folders hold 286/286 images. The CNN-feature variant takes the
  first 286 rows of each class from `Iris.csv`. Unless filenames encode the same patient,
  each combined sample is two different people's eyes.
- **M4. Iris dataset size mismatch.** `Iris - Small` has 572 images (286/286, used in the
  combined experiment). `IrisCrop` has 1,600 (800/800). The thesis says the JNMCH iris
  set has 800 images (400/400), and `Iris.csv` as loaded in the combined notebook has
  400/400 rows, even though the iris notebook writes it from `IrisCrop`. Check whether `IrisCrop` contains augmented or duplicated
  images; duplicates across folds would inflate accuracy.
- **M5. Test set used for model selection.** The ResNet notebook uses the test split as
  `validation_data` for EarlyStopping and ModelCheckpoint (best `val_accuracy`). The
  thesis's "Grid Search" hyperparameters (C=3.0, max_depth=100, ...) have no code. If they
  were chosen on test accuracy, the reported numbers are optimistic.
- **M6. CNN-feature leakage.** In the iris notebook, a CNN trained on one split is used to
  extract features for *all* images. The SVM is then evaluated on a new random split, so
  its test images were in the CNN's training data. The same features feed `Iris.csv`.
- **M7. Age confound.** Thesis data description: diabetic iris subjects have mean age
  43.8, median 44; non-diabetic mean 30.9, median 26. A classifier may be detecting age
  rather than diabetes. Any claim needs an age-matched or age-adjusted check.
- **M8. Raw pixels, no scaling.** Classical models use flattened 150×150×3 pixels (67,500
  features) with no scaling. Logistic regression did not converge. Feature scaling or
  dimensionality reduction should happen inside each CV fold.
- **M9. Accuracy only.** The thesis tables report accuracy. Report sensitivity,
  specificity, F1, ROC-AUC and confusion matrices, with mean ± std over folds.
- **M10. ResNet notebook mixes datasets.** It stacks iris and conjunctiva images as
  separate samples (axis=0), a different experiment from the feature-concatenation
  "combined" experiment.

## Not in the repo

- The Parsa et al. iris dataset experiments (thesis Table 2).
- A conjunctiva-only notebook (thesis Experiment II, Table 3).
- The code that segments iris and conjunctiva (Otsu, morphology, contours, mask). The
  notebooks load pre-cropped folders.
- Grid search code.
- MobileNet (an image `images/Iris+MobileNet.jpg` exists, but no code).
