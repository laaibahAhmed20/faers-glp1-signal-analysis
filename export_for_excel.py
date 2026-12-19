import pandas as pd
from pathlib import Path

base_dir = Path(__file__).resolve().parent.parent
ascii_dir = base_dir / "DATA" / "ASCII"
reports_dir = base_dir / "REPORTS"

print("1/3 Cutting out Semaglutide reports from DRUG26Q3...")
drug_df = pd.read_csv(
    ascii_dir / "DRUG26Q3.txt",
    sep="$",
    usecols=["primaryid", "role_cod", "drugname", "prod_ai"],
    low_memory=False
)

is_ps = drug_df["role_cod"] == "PS"
is_sema = (
    drug_df["prod_ai"].str.contains("SEMAGLUTIDE", case=False, na=False) |
    drug_df["drugname"].str.contains("SEMAGLUTIDE|OZEMPIC|WEGOVY|RYBELSUS", case=False, na=False)
)
sema_drugs = drug_df[is_ps & is_sema].drop_duplicates(subset=["primaryid"])

print("2/3 Matching adverse reactions from REAC26Q3...")
reac_df = pd.read_csv(
    ascii_dir / "REAC26Q3.txt",
    sep="$",
    usecols=["primaryid", "pt"],
    low_memory=False
)
merged_df = pd.merge(sema_drugs, reac_df, on="primaryid", how="inner")

print("3/3 Saving clean Excel file to REPORTS...")
excel_path = reports_dir / "semaglutide_2026Q3_analysis.xlsx"
with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
    merged_df.to_excel(writer, sheet_name="Raw_Reactions", index=False)
    top_reactions = merged_df["pt"].value_counts().reset_index()
    top_reactions.columns = ["Adverse_Reaction_PT", "Report_Count"]
    top_reactions.to_excel(writer, sheet_name="Reaction_Counts", index=False)

print(f"\nDONE! Close Python and open this file in Excel:\n{excel_path}")
