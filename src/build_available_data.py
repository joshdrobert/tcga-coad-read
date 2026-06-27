from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = PROJECT_ROOT
sys.path.append(str(REPO_ROOT / "_shared" / "02_common_functions"))

from tcga_clinical import build_tcga_analysis_table, download_clinical_xml, parse_xml_directory, write_summary_tables  # noqa: E402


def build_project(project_id: str) -> pd.DataFrame:
    raw_dir = PROJECT_ROOT / "data_raw" / project_id
    manifest = raw_dir / f"{project_id}_gdc_file_manifest.csv"
    xml_dir = raw_dir / "clinical_xml"
    status = download_clinical_xml(manifest, xml_dir)
    (PROJECT_ROOT / "tables").mkdir(parents=True, exist_ok=True)
    status.to_csv(PROJECT_ROOT / "tables" / f"table_{project_id.lower()}_clinical_xml_download_status.csv", index=False)
    parsed = parse_xml_directory(xml_dir)
    parsed.to_csv(PROJECT_ROOT / "data_processed" / f"{project_id.lower()}_clinical_xml_flat.csv", index=False)
    return build_tcga_analysis_table(parsed, project_id)


def main() -> None:
    (PROJECT_ROOT / "data_processed").mkdir(parents=True, exist_ok=True)
    analysis = pd.concat([build_project("TCGA-COAD"), build_project("TCGA-READ")], ignore_index=True)
    analysis.to_csv(PROJECT_ROOT / "data_processed" / "tcga_coad_read_analysis_cohort.csv", index=False)
    write_summary_tables(analysis, PROJECT_ROOT / "tables")
    print(f"Wrote TCGA-COAD/READ cohort: {len(analysis):,} patients")


if __name__ == "__main__":
    main()

