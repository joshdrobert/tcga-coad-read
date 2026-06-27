from __future__ import annotations

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def yn(series: pd.Series) -> pd.Series:
    return series.fillna("").astype(str).str.upper().str.contains("YES|ABNORMAL|LOSS|MUTATION").astype(int)


def build_flat(project: str) -> pd.DataFrame:
    path = PROJECT_ROOT / "data_processed" / f"{project.lower()}_clinical_xml_flat.csv"
    df = pd.read_csv(path)
    cols = [
        "submitter_id",
        "microsatellite_instability",
        "loss_expression_of_mismatch_repair_proteins_by_ihc",
        "loss_expression_of_mismatch_repair_proteins_by_ihc_result",
        "kras_gene_analysis_performed",
        "kras_mutation_found",
        "kras_mutation_codon",
        "braf_gene_analysis_performed",
        "braf_gene_analysis_result",
        "preoperative_pretreatment_cea_level",
        "radiation_therapy",
        "therapy_type",
        "drug_name",
        "new_tumor_event_after_initial_treatment",
        "days_to_new_tumor_event_after_initial_treatment",
    ]
    return df[[c for c in cols if c in df.columns]].drop_duplicates("submitter_id", keep="first")


def main() -> None:
    base = pd.read_csv(PROJECT_ROOT / "data_processed" / "tcga_coad_read_clinical_expression_cohort.csv")
    flat = pd.concat([build_flat("TCGA-COAD"), build_flat("TCGA-READ")], ignore_index=True).drop_duplicates("submitter_id", keep="first")
    enriched = base.merge(flat, on="submitter_id", how="left")
    enriched["msi_reported_positive"] = yn(enriched.get("microsatellite_instability", pd.Series(index=enriched.index, dtype=object)))
    enriched["mmr_loss_reported"] = yn(enriched.get("loss_expression_of_mismatch_repair_proteins_by_ihc", pd.Series(index=enriched.index, dtype=object)))
    enriched["kras_mutation_reported"] = yn(enriched.get("kras_mutation_found", pd.Series(index=enriched.index, dtype=object)))
    enriched["braf_abnormal_reported"] = yn(enriched.get("braf_gene_analysis_result", pd.Series(index=enriched.index, dtype=object)))
    enriched["cea_numeric"] = pd.to_numeric(enriched.get("preoperative_pretreatment_cea_level"), errors="coerce")
    enriched["radiation_received"] = yn(enriched.get("radiation_therapy", pd.Series(index=enriched.index, dtype=object)))
    enriched["systemic_therapy_recorded"] = enriched.get("therapy_type", pd.Series(index=enriched.index, dtype=object)).notna().astype(int)
    enriched["new_tumor_event"] = yn(enriched.get("new_tumor_event_after_initial_treatment", pd.Series(index=enriched.index, dtype=object)))
    enriched.to_csv(PROJECT_ROOT / "data_processed" / "tcga_coad_read_msi_mutation_expression_cohort.csv", index=False)
    enriched[["msi_reported_positive", "mmr_loss_reported", "kras_mutation_reported", "braf_abnormal_reported", "radiation_received", "systemic_therapy_recorded", "new_tumor_event"]].sum().reset_index().rename(columns={"index": "feature", 0: "positive_n"}).to_csv(
        PROJECT_ROOT / "tables" / "table_msi_mutation_feature_counts.csv", index=False
    )
    print(f"Wrote COAD/READ MSI/mutation enriched cohort: {len(enriched):,}")


if __name__ == "__main__":
    main()

