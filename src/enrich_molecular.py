from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = PROJECT_ROOT
sys.path.append(str(REPO_ROOT / "_shared" / "02_common_functions"))

from gdc_molecular import CANCER_PANELS, build_expression_matrix, download_expression_files, merge_expression  # noqa: E402


def enrich_one(project_id: str) -> pd.DataFrame:
    raw_dir = PROJECT_ROOT / "data_raw" / project_id
    manifest = raw_dir / f"{project_id}_gdc_file_manifest.csv"
    expr_dir = raw_dir / "rna_seq_star_counts"
    status_csv = PROJECT_ROOT / "tables" / f"table_{project_id.lower()}_rna_seq_download_status.csv"
    matrix_csv = PROJECT_ROOT / "data_processed" / f"{project_id.lower()}_expression_panel.csv"
    status = download_expression_files(manifest, expr_dir)
    status.to_csv(status_csv, index=False)
    return build_expression_matrix(status_csv, CANCER_PANELS["COAD_READ"], matrix_csv)


def main() -> None:
    coad = enrich_one("TCGA-COAD")
    read = enrich_one("TCGA-READ")
    expression = pd.concat([coad, read], ignore_index=True).drop_duplicates("submitter_id", keep="first")
    expression_csv = PROJECT_ROOT / "data_processed" / "tcga_coad_read_expression_panel.csv"
    expression.to_csv(expression_csv, index=False)
    merged = merge_expression(PROJECT_ROOT / "data_processed" / "tcga_coad_read_analysis_cohort.csv", expression_csv, PROJECT_ROOT / "data_processed" / "tcga_coad_read_clinical_expression_cohort.csv")
    print(f"Wrote TCGA-COAD/READ expression-enriched cohort: {len(merged):,} patients")


if __name__ == "__main__":
    main()

