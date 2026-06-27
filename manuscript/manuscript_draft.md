# An Open-Source Genomic-Clinical Risk Score for Colorectal Cancer Outcomes Using TCGA-COAD and TCGA-READ

## Abstract

### Background
Clinical and molecular TCGA colorectal cancer data can support interpretable outcome prediction.

### Objective
To develop a reproducible colorectal cancer risk-score pipeline using TCGA-COAD and TCGA-READ.

### Methods
Open clinical XML supplements were downloaded from GDC and parsed into a combined patient-level cohort. A first-pass clinical-only logistic model predicted death event status using age, sex, project, stage, TNM variables, and primary site.

### Results
The cohort includes 486 patients with 101 death events. In held-out validation, the clinical-only model achieved AUROC 0.640, AUPRC 0.329, and Brier score 0.230.

### Conclusions
The current clinical-only model is a baseline. Molecular features and disease-free/progression endpoints are needed for a full genomic-clinical score.

## Introduction

## Methods

### Data Source
TCGA-COAD and TCGA-READ open clinical supplements and GDC manifests were downloaded through GDC APIs.

### Predictors
Predictors included project ID, sex, age, pathologic stage, TNM fields, and primary site.

### Outcome
The first-pass endpoint was death event status parsed from clinical XML.

### Model Development
A logistic regression model was fit with categorical encoding, numeric scaling, and a held-out validation split. Coefficients were converted into an integer score table.

## Results

Generated outputs include processed cohort files, missingness and characteristics tables, model performance, and an integer score table.

## Discussion

The current model is clinically interpretable but limited by absence of molecular predictors and curated recurrence endpoints.

## Limitations

Single public database, clinical-only predictors, internal validation only.

## Conclusion

The colorectal project now has a complete first-pass clinical baseline and is ready for molecular feature selection.

