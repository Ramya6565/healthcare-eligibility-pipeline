import pandas as pd
import yaml
import re
from datetime import datetime

# -----------------------------
# Helper transformation methods
# -----------------------------

def title_case(value):
    if pd.isna(value):
        return None
    return str(value).strip().title()

def normalize_email(value):
    if pd.isna(value):
        return None
    return str(value).strip().lower()

def normalize_phone(value):
    if pd.isna(value):
        return None
    digits = re.sub(r"\D", "", str(value))
    if len(digits) == 10:
        return f"{digits[0:3]}-{digits[3:6]}-{digits[6:]}"
    return None

def parse_dob(value):
    if pd.isna(value):
        return None
    for fmt in ("%m/%d/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(str(value), fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None

# -----------------------------
# Main pipeline
# -----------------------------

def run_pipeline(config_path="config/partners.yaml"):
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)

    unified_df = []

    for partner_name, partner_cfg in config["partners"].items():
        df = pd.read_csv(
            partner_cfg["file_path"],
            delimiter=partner_cfg["delimiter"]
        )

        # Rename columns using config-driven mapping
        df = df.rename(columns=partner_cfg["column_mapping"])

        # Keep only standardized columns
        df = df[list(partner_cfg["column_mapping"].values())]

        # Apply transformations
        df["first_name"] = df["first_name"].apply(title_case)
        df["last_name"] = df["last_name"].apply(title_case)
        df["dob"] = df["dob"].apply(parse_dob)
        df["email"] = df["email"].apply(normalize_email)
        df["phone"] = df["phone"].apply(normalize_phone)

        # Add partner code
        df["partner_code"] = partner_cfg["partner_code"]

        # Optional validation: drop rows with missing external_id
        df = df[df["external_id"].notna()]

        unified_df.append(df)

    final_df = pd.concat(unified_df, ignore_index=True)

    final_df.to_csv("output/eligibility_unified.csv", index=False)
    print("Pipeline completed. Output written to output/eligibility_unified.csv")

# -----------------------------
# Entry point
# -----------------------------

if __name__ == "__main__":
    run_pipeline()
