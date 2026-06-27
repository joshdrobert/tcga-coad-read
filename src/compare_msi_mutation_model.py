from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = PROJECT_ROOT
sys.path.append(str(REPO_ROOT / "_shared" / "02_common_functions"))

from model_comparison import compare_feature_sets  # noqa: E402


def main() -> None:
    data = pd.read_csv(PROJECT_ROOT / "data_processed" / "tcga_coad_read_msi_mutation_expression_cohort.csv")
    clinical = ["project_id", "sex", "age_at_diagnosis_years", "pathologic_stage", "pathologic_t", "pathologic_n", "pathologic_m", "primary_site"]
    msi_mut = ["msi_reported_positive", "mmr_loss_reported", "kras_mutation_reported", "braf_abnormal_reported", "cea_numeric", "radiation_received", "systemic_therapy_recorded", "new_tumor_event"]
    expression = [c for c in data.columns if c.startswith("expr_")]
    compare_feature_sets(
        data,
        "event_death",
        {
            "clinical_only": clinical,
            "clinical_msi_mutation": clinical + msi_mut,
            "clinical_msi_mutation_expression": clinical + msi_mut + expression,
        },
        PROJECT_ROOT / "tables" / "table_msi_mutation_model_comparison.csv",
    )
    print("Wrote COAD/READ MSI/mutation model comparison")


if __name__ == "__main__":
    main()

