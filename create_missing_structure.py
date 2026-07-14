from pathlib import Path
import json

PROJECT_ROOT = Path(".")

folders = [
    "data/raw/olist",
    "data/raw/m5",
    "data/interim/cleaned",
    "data/processed/marts",
    "data/processed/features",
    "data/processed/dashboard_exports",
    "data/sample",

    "notebooks",

    "src/ingestion",
    "src/preprocessing",
    "src/features",
    "src/marts",
    "src/models",
    "src/api",
    "src/utils",

    "sql",

    "dashboards/powerbi",
    "dashboards/screenshots",

    "docs",

    "outputs/figures",
    "outputs/tables",
    "outputs/model_results",
    "outputs/reports",

    "future_industrial/dbt_placeholder",
    "future_industrial/docker_placeholder",
    "future_industrial/airflow_placeholder",
    "future_industrial/great_expectations_placeholder",
    "future_industrial/mlflow_placeholder",
]

files_with_content = {
    "README.md": """# Retail Growth Analytics Platform

This project builds an MVP retail analytics workflow using Python, DuckDB, CSV exports, and Power BI.

## Current Version

MVP version.

## Future Upgrade

The project structure leaves space for future industrial upgrades including PostgreSQL, dbt, Docker, Airflow, Great Expectations, MLflow, and API endpoints.
""",

    "requirements.txt": """pandas
numpy
matplotlib
scikit-learn
duckdb
jupyter
openpyxl
pyarrow
sqlalchemy
python-dotenv
""",

    "environment.yml": """name: retail_da
channels:
  - conda-forge
  - defaults
dependencies:
  - python=3.12
  - pip
  - pandas
  - numpy
  - matplotlib
  - scikit-learn
  - jupyter
  - sqlalchemy
  - pip:
      - duckdb
      - openpyxl
      - pyarrow
      - python-dotenv
""",

    ".gitignore": """# Python
__pycache__/
*.pyc
.ipynb_checkpoints/

# Environment
.env
.venv/
env/
retail_da/

# Data - keep folder structure, ignore actual data files
data/raw/**/*.csv
data/raw/**/*.xlsx
data/raw/**/*.parquet
data/interim/**/*.csv
data/interim/**/*.xlsx
data/interim/**/*.parquet
data/processed/**/*.csv
data/processed/**/*.xlsx
data/processed/**/*.parquet

# Outputs
outputs/**/*.csv
outputs/**/*.xlsx
outputs/**/*.parquet
outputs/**/*.png
outputs/**/*.jpg

# Models
*.pkl
*.joblib
mlruns/

# Power BI
*.pbix

# System
.DS_Store
Thumbs.db
""",

    ".env.example": """RAW_DATA_DIR=data/raw
INTERIM_DATA_DIR=data/interim
PROCESSED_DATA_DIR=data/processed
DASHBOARD_EXPORT_DIR=data/processed/dashboard_exports
""",

    "docs/business_requirement.md": "# Business Requirement\n",
    "docs/data_dictionary.md": "# Data Dictionary\n",
    "docs/metric_definitions.md": "# Metric Definitions\n",
    "docs/analysis_plan.md": "# Analysis Plan\n",
    "docs/future_industrial_upgrade_plan.md": "# Future Industrial Upgrade Plan\n",
    "docs/final_business_report.md": "# Final Business Report\n",

    "sql/01_create_views_duckdb.sql": "-- DuckDB views will be defined here.\n",
    "sql/02_sales_analysis.sql": "-- Sales analysis SQL queries.\n",
    "sql/03_customer_analysis.sql": "-- Customer analysis SQL queries.\n",
    "sql/04_delivery_analysis.sql": "-- Delivery analysis SQL queries.\n",

    "src/ingestion/__init__.py": "",
    "src/ingestion/load_raw_data.py": "",

    "src/preprocessing/__init__.py": "",
    "src/preprocessing/clean_olist.py": "",
    "src/preprocessing/clean_m5.py": "",

    "src/features/__init__.py": "",
    "src/features/customer_features.py": "",
    "src/features/delivery_features.py": "",
    "src/features/forecasting_features.py": "",

    "src/marts/__init__.py": "",
    "src/marts/build_marts.py": "",

    "src/models/__init__.py": "",
    "src/models/baseline_forecast.py": "",
    "src/models/evaluate_forecast.py": "",

    "src/api/__init__.py": "",
    "src/api/future_api_contract.py": '''"""
Future API contract for the industrial version.

The MVP version exports CSV files for Power BI.
The future version can expose analytics outputs through FastAPI.
"""

def get_sales_summary():
    raise NotImplementedError("Planned for industrial upgrade.")

def get_customer_segments():
    raise NotImplementedError("Planned for industrial upgrade.")

def get_delivery_performance():
    raise NotImplementedError("Planned for industrial upgrade.")

def get_forecast():
    raise NotImplementedError("Planned for industrial upgrade.")

def get_inventory_risk():
    raise NotImplementedError("Planned for industrial upgrade.")
''',

    "src/utils/__init__.py": "",
    "src/utils/paths.py": "",
    "src/utils/data_checks.py": "",
    "src/utils/io_helpers.py": "",
}

notebook_files = [
    "notebooks/01_data_understanding.ipynb",
    "notebooks/02_data_cleaning_validation.ipynb",
    "notebooks/03_sales_customer_eda.ipynb",
    "notebooks/04_customer_rfm_segmentation.ipynb",
    "notebooks/05_delivery_review_analysis.ipynb",
    "notebooks/06_sales_forecasting_baseline.ipynb",
    "notebooks/07_business_insights_summary.ipynb",
]


created = []
skipped = []


def create_folder_if_missing(relative_path: str):
    path = PROJECT_ROOT / relative_path

    if not path.exists():
        path.mkdir(parents=True, exist_ok=True)
        created.append(str(path))
    else:
        skipped.append(str(path))

    # Git does not track empty folders. Add .gitkeep only if folder is empty.
    gitkeep = path / ".gitkeep"
    if not any(path.iterdir()):
        gitkeep.write_text("", encoding="utf-8")
        created.append(str(gitkeep))


def create_file_if_missing(relative_path: str, content: str = ""):
    path = PROJECT_ROOT / relative_path
    path.parent.mkdir(parents=True, exist_ok=True)

    if path.exists():
        skipped.append(str(path))
        return

    path.write_text(content, encoding="utf-8")
    created.append(str(path))


def create_notebook_if_missing(relative_path: str):
    path = PROJECT_ROOT / relative_path
    path.parent.mkdir(parents=True, exist_ok=True)

    if path.exists():
        skipped.append(str(path))
        return

    title = path.stem.replace("_", " ").title()

    notebook = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    f"# {title}\n",
                    "\n",
                    "This notebook is part of the Retail Growth Analytics Platform project.\n",
                ],
            }
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {
                "name": "python",
                "pygments_lexer": "ipython3",
            },
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }

    path.write_text(json.dumps(notebook, indent=2), encoding="utf-8")
    created.append(str(path))


for folder in folders:
    create_folder_if_missing(folder)

for relative_path, content in files_with_content.items():
    create_file_if_missing(relative_path, content)

for notebook in notebook_files:
    create_notebook_if_missing(notebook)


print("\nCreated files/folders:")
for item in created:
    print(f"  + {item}")

print("\nSkipped existing files/folders:")
for item in skipped:
    print(f"  = {item}")

print("\nDone. Existing files were not overwritten.")