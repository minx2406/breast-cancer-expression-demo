# Why breast cancer is not a single molecular disease

**Research entry 17 · Illustrative computational exercise on synthetic data**

## Source

The Cancer Genome Atlas Network (2012). Comprehensive molecular portraits of human breast tumours. *Nature*. https://doi.org/10.1038/nature11412

## Research motivation

Two tumours with the same anatomical origin can differ substantially in their molecular characteristics. Understanding that heterogeneity is one reason cancer genomics has become central to research on the biology of disease.

## Methods and evidence

The TCGA study integrated multiple layers of molecular measurements, including gene expression, DNA changes, methylation and protein information, in breast tumour samples. The researchers examined how molecular patterns formed groups and related to previously described tumour subtypes.

## Finding

The analysis identified four major classes when combining evidence from several platforms, while showing that each group contains considerable variation. This supports research that considers molecular diversity rather than treating all breast tumours as biologically identical.

## Critical appraisal

Classification is not an individualized treatment recommendation. Cohort composition, platform differences and confounding clinical variables all affect apparent associations. A candidate biomarker needs independent validation, and expression differences are not necessarily causal.

## Computational or methodological companion

Compare fictional gene-expression profiles across two invented groups. Report group means and log2 mean ratios with a pseudocount; no patient data or biomarker validation.

**Evidence classification:** Fictional teaching data — not original paper measurements.

![Generated analysis chart](chart.png)

### Reproduce the companion

From this folder, run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python analysis.py
```

Files: `data.json` (inputs and provenance), `analysis.py` (runnable demonstration), `analysis.ipynb` (editable notebook), `results.csv` and `chart.png` (generated outputs). The Python script was executed; the notebook is supplied as equivalent source. This is not a full paper reproduction. No experimental results, model improvements, clinical predictions or patient-level findings are claimed.

## Next research question

This paper is an important foundation for my interest in cancer expression and survival analysis. Before investigating a prognostic association, I would want to understand whether it reflects a cell population, a tumour subtype, or a genuine independent outcome relationship.

## Publication links

Add the URL of your matching Medium article after publication. Keep this as a paper-review and educational-analysis entry rather than presenting it as original scientific research.

