# Healthcare Eligibility Pipeline

## Overview
This project implements a configuration-driven data ingestion pipeline that processes member eligibility files from multiple healthcare partners with varying file formats. The pipeline standardizes partner-specific data into a unified schema suitable for downstream consumption.

## Project Structure
healthcare pipeline/
├── data/
│   └── raw/
│       ├── acme.txt
│       └── bettercare.csv
├── config/
│   └── partners.yaml
├── src/
│   └── pipeline.py
├── output/
│   └── eligibility_unified.csv
└── README.md

## How to Run
1. Install dependencies:
   pip install pandas pyyaml

2. Navigate to the project root:
   cd "healthcare pipeline"

3. Run the pipeline:
   python src/pipeline.py

4. Output will be generated at:
   output/eligibility_unified.csv

## Configuration-Driven Design
Partner-specific details such as file paths, delimiters, column mappings, and partner codes are defined in `config/partners.yaml`. The core ingestion logic does not contain any partner-specific conditional logic.

## Adding a New Partner
To onboard a new partner:
1. Add the raw file to `data/raw/`
2. Add a new partner entry in `config/partners.yaml` with:
   - file_path
   - delimiter
   - column_mapping
   - partner_code
3. Run the pipeline without modifying any code

## Data Transformations
- Names are converted to Title Case
- Dates of birth are normalized to ISO-8601 (YYYY-MM-DD)
- Emails are converted to lowercase
- Phone numbers are formatted as XXX-XXX-XXXX
- Records with missing external_id are excluded

## Assumptions
- Input files include headers
- Date formats are limited to MM/DD/YYYY or YYYY-MM-DD
- Phone numbers contain 10 digits after normalization

## Optional Enhancements
- Additional validation rules
- Dead-letter handling for malformed rows
- Support for more date formats
