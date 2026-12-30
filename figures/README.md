# Reproducing the evaluation charts

From the repository root, run [`python figures/plot.py`](plot.py) with Matplotlib installed. This redraws [the heatmap](metrics.png) and [the confusion matrices](confusion-matrices.png) from saved results without retraining the models.

- [metrics.csv](metrics.csv) preserves the two-decimal scores from Table 2.2 on page 7 of the [final report](../Bioinf_ReportFinal.pdf). Precision is the report’s positive predictive value (PPV).
- [counts.csv](counts.csv) contains the original counts for the [578-feature random forest](../Models%20Evaluation/Random%20Forest/RandomForrest/578%20features/New%20Text%20Document.txt), [158-feature random forest](../Models%20Evaluation/Random%20Forest/RandomForrest/158%20features/New%20Text%20Document.txt) and [Transformer](../Models%20Evaluation/Transformer/Confusion%20matrix.png). Rows in each matrix are true classes and columns are predicted classes.

## Original figures from the report

| Page | Figure |
|---|---|
| 3 | [Dataset overlap](report/overlap.png) and [principal component analysis](report/pca.png) |
| 5 | Class distribution [before](report/before-oversampling.jpeg) and [after oversampling](report/after-oversampling.jpeg) |
| 6 | [Transformer validation accuracy](report/validation-accuracy.jpeg) |
| 8 | [Cross-validation AUC for seven models](report/cross-validation-auc.jpeg) |
| 12 | [Reference xylanase](report/reference.png) and [candidate 2](report/candidate-2.png). Table 3.1 gives the structural scores. |

The [original evaluation folder](../Models%20Evaluation/) also contains the ROC curves and random forest plots.
