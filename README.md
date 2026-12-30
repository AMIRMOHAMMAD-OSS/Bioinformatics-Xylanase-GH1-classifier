# Identifying xylanase genes in rumen samples

Pedram Daliri, Ali Asadi and I searched DNA sequences from the rumen microbiome for genes that might encode xylanases, the enzymes that break down xylan.

## Predicted structures

We compared the predicted structures of three candidates with a reference xylanase. The second candidate is shown here.

| Reference xylanase (7D88) | Candidate 2 |
|:---:|:---:|
| <img src="figures/report/reference.png" width="370" alt="Predicted fold of the reference xylanase"> | <img src="figures/report/candidate-2.png" width="370" alt="Predicted fold of the second rumen candidate"> |

## Classifier performance

Table 2.2 of our report gives both random forests an accuracy of 0.99 after rounding. The 578-feature model made **9 errors in 1,596 cases**, compared with **23** for the 158-feature model.

![Heatmap of accuracy, sensitivity, specificity and precision for eight classifier configurations](figures/metrics.png)

We evaluated the Transformer separately on 736 cases. Orange cells show misclassifications.

![Confusion matrices showing 9 and 23 random forest errors and 46 Transformer errors](figures/confusion-matrices.png)

[Cross-validation AUC for seven models](figures/report/cross-validation-auc.jpeg) · [Transformer validation accuracy](figures/report/validation-accuracy.jpeg) · [ROC curves](Models%20Evaluation/Models%20Comparison/ROC%20curve.png)

## Results

Candidate 1 most closely resembled the reference structure. Whether any of the three proteins can break down xylan remains unconfirmed.

| Candidate | Predicted score | TM-score (candidate) | TM-score (reference) | RMSD (Å) |
|:---|---:|---:|---:|---:|
| 1 | 0.78 | 0.80750 | 0.65432 | 1.60 |
| 2 | 0.64 | 0.74323 | 0.43092 | 1.72 |
| 3 | 0.49 | 0.76794 | 0.30720 | 1.79 |

[Project report (Persian)](Bioinf_ReportFinal.pdf) · [Classification notebook](Transformer_Xylanase.ipynb) · [Original figures and plotting script](figures/README.md)
