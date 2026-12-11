# COP_3045_2026_Fall_Team_4
✨ AI & Data Science Job Market Analysis 🤖

Turning job market data into insights about the future of AI and data science careers. 📊💼

⸻

## 🌷 Project Overview

The AI & Data Science Job Market Analysis is a collaborative project developed by a team of four students at Florida International University (FIU) for COP 3045.

The project explores the AI and data science job market through data collection, database development, data cleaning, exploratory data analysis, visualization, and automated reporting.

By transforming raw datasets into structured analytical outputs, the project demonstrates how Python and data science tools can help organize information and explore employment trends.

## 🎯 Project Objectives

* 📥 Collect and consolidate job market datasets.
* 🧹 Clean and prepare data for analysis.
* 🗄️ Build a database and analytical dataset.
* 🔎 Perform exploratory data analysis (EDA).
* 📊 Visualize patterns and distributions in the data.
* 📝 Generate an automated PDF report.

## ⚙️ Project Workflow

1. 📂 Raw Data
2. 📥 Data Collection & Consolidation
3. 🗄️ Database & Analytical Dataset
4. 🧹 Data Cleaning & Preparation
5. 🔎 Exploratory Data Analysis
6. 📈 Visualizations & Automated Reporting
7. ✨ Final Project Report

## 📊 What We Explore

Our project includes datasets and analyses related to:

* 💼 AI and data science job postings
* 🌎 Country-level AI job market trends
* 🛠️ In-demand technical skills
* 📅 Job postings across different years
* 💰 Salary differences by experience level
* 🏠 Remote, hybrid, and on-site work arrangements
* 🏷️ Standardized job titles and job categories

Findings and conclusions depend on the available datasets and the analyses performed by the team.

### 📚 Dataset Sources

The application reads the five CSV files included in `00_Raw_Data/`; no download or API key is needed to run it:

| File | Role |
|---|---|
| `ai_jobs.csv` | Individual job postings, salary bounds, and experience requirements |
| `country_ai_trends.csv` | Country/year job-market statistics |
| `job_title_mapping.csv` | Original job titles mapped to standardized titles and role categories |
| `skills_demand.csv` | Skill records linked to jobs by exact job ID |
| `data_dictionary.csv` | Source column descriptions |

The original publisher, download URL, and dataset license are not recorded in this repository. The team must confirm and add that attribution before submission; these files should not be described as independently collected or representative of the entire job market.

## 🛠️ Tech Stack

### 💻 Languages & Libraries

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0?style=for-the-badge)

### 🗄️ Database & Reporting

![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge)
![FPDF](https://img.shields.io/badge/FPDF-PDF%20Reports-E44D26?style=for-the-badge)

### 🤝 Development & Collaboration

![Conda](https://img.shields.io/badge/Conda-44A833?style=for-the-badge&logo=anaconda&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

---

**✨ How We Used These Technologies**

- 🐍 **Python:** Main programming language for the data science workflow.
- 🧹 **Pandas & NumPy:** Data processing, cleaning, and analysis.
- 📊 **Matplotlib & Seaborn:** Data visualization and exploratory analysis.
- 🗄️ **SQLite & SQLAlchemy:** Database storage and management.
- 📝 **fpdf2:** Automated PDF report generation.
- 🌱 **Conda:** Python environment and dependency management.
- 🔄 **Git & GitHub:** Version control and team collaboration.

*Built collaboratively by a team of four FIU students. 💗*

Key concepts in practice:

* CSV data handling and consolidation across related datasets
* Data cleaning and transformation before analysis
* Connecting individual scripts into a reproducible workflow

## 🚀 Getting Started: Installation and Usage

Install Miniconda or Anaconda first, then open a Conda-enabled terminal (for example, Anaconda Prompt on Windows). Git is needed for the clone command; alternatively, download and extract the repository ZIP and open a terminal in its project folder.

1. Clone the repository

   ```bash
   git clone https://github.com/Oliver102274/COP_3045_2026_Fall_Team_4.git
   ```

2. Navigate to the project folder

   ```bash
   cd COP_3045_2026_Fall_Team_4
   ```

3. Create and activate the Conda environment (with Conda installed)

   ```bash
   conda env create -f environment.yml
   conda activate cop3045
   ```

4. Install the `data_preparation` and `reporting` packages

   From the repository root, where `pyproject.toml` is located:

   ```bash
   python -m pip install -e .
   ```

   Install once per environment and project folder. Reinstall if you move the folder or change package configuration; ordinary Python-file updates do not require it.

5. Run the application

   From the repository root, run the complete workflow:

   ```bash
   python Application/main.py
   ```

   The final PDF is saved to `05-Report/project_report.pdf`. Running the application replaces generated database, CSV, chart, and PDF files. Use a separate copy to preserve existing outputs.

### Environment Notes

`environment.yml` lists the project's pinned dependencies, including Python 3.14.7, `fpdf2==2.8.9`, and test/build tools. `pyproject.toml` installs the `data_preparation` and `reporting` packages in editable mode.

The updated report uses **fpdf2**, not legacy `fpdf`. Do not install both distributions in the same environment because they share the `fpdf` import name.

## 📈 Visualizations & Reporting

The automated reporting component includes visualizations such as:

* 📅 Job postings by year
* 💰 Salary by experience level
* 🏷️ Standardized job title distributions
* 🏠 Work arrangement distributions

Running the application generates `05-Report/project_report.pdf`: six pages covering the dataset summary and statistics, four visualizations, and key findings and limitations. The four report charts are saved alongside it:

- `standardized_title_postings.png`
- `salary_by_experience_level.png`
- `work_arrangement_distribution.png`
- `job_postings_by_year.png`

Earlier stages write consolidated CSVs under `01_Data_Collection/output/`, the database and analytical CSV under `02_Database/`, `03_Data_Cleaning/clean_data.csv`, and EDA tables and charts under `04_EDA/output/`. Running the full application regenerates these outputs, including the database.

### Run Preparation Stages Individually

From the repository root with `cop3045` activated:

```bash
python 01_Data_Collection/data_collection.py
python 02_Database/instantiate_database.py
python 02_Database/create_analytical_dataset.py
python 03_Data_Cleaning/clean_data.py
```

Database creation reads the raw CSVs directly; analytical creation needs the database, and cleaning needs the analytical CSV. Running these commands replaces the corresponding generated outputs. Use a separate project copy to preserve existing outputs.

### 📝 Generate Only the PDF

After activating the environment, run from the repository root:

```bash
python 05-Report/generate_report.py
```

After installing the project with `python -m pip install -e .`, you can also run:

```bash
python -m reporting.cli
```

This module command works from another working directory and uses paths in the installed source checkout. Both commands require `03_Data_Cleaning/clean_data.csv`; run the full application first if it is missing. They replace the PDF and four report charts.

## 📁 Repository Structure

```text
COP_3045_2026_Fall_Team_4/
|-- 00_Raw_Data/                          # Original source datasets
|   |-- ai_jobs.csv                       # Job postings and salary information
|   |-- country_ai_trends.csv             # Country/year job-market statistics
|   |-- data_dictionary.csv               # Source column descriptions
|   |-- job_title_mapping.csv             # Standardized titles and role categories
|   `-- skills_demand.csv                 # Skills linked to job IDs
|-- 01_Data_Collection/
|   |-- data_collection.py                # Load and consolidate job/skill records
|   `-- output/                           # Consolidated and unmatched-skills CSVs
|-- 02_Database/
|   |-- instantiate_database.py           # Create the five SQLite source tables
|   |-- create_analytical_dataset.py       # Build and export one row per job
|   |-- project.db                        # Generated SQLite database
|   `-- consolidated_data_database.csv    # Generated analytical dataset
|-- 03_Data_Cleaning/
|   |-- clean_data.py                     # Run the cleaning workflow
|   `-- clean_data.csv                    # Prepared dataset for EDA and reporting
|-- 04_EDA/
|   |-- nongraphical_analysis.py           # Run the non-graphical EDA workflow
|   |-- nongraphical/
|   |   |-- __init__.py                   # Expose NonGraphicalAnalyzer and table builders
|   |   |-- tables.py                     # Reusable descriptive table functions
|   |   `-- analyzer.py                   # NonGraphicalAnalyzer class and console report
|   |-- eda_analysis.py                   # Generate exploratory charts
|   `-- output/                           # Generated analysis tables and charts
|-- 05-Report/
|   |-- generate_report.py                # Run automated PDF reporting
|   |-- reporting/
|   |   |-- __init__.py                   # Expose ReportGenerator
|   |   |-- analysis.py                   # Validate data and calculate report findings
|   |   |-- charts.py                     # Reusable EDA and report chart functions
|   |   |-- cli.py                        # Typed reporting entry point
|   |   `-- report.py                     # ReportGenerator class and PDF layout
|   |-- project_report.pdf                # Generated PDF report
|   `-- *.png                             # Four generated report charts
|-- Application/
|   `-- main.py                           # Coordinate all seven workflow stages
|-- data_preparation/                     # Reusable data_preparation package
|   |-- __init__.py                       # Expose public functions and DataCleaner
|   |-- loading.py                        # Discover and read source CSV files
|   |-- validation.py                     # Check required sources, columns, and keys
|   |-- database.py                       # Create databases and read source tables
|   |-- analytical.py                     # Join datasets and calculate skills coverage
|   `-- cleaning.py                       # DataCleaner class and cleaning operations
|-- tasks/                                # Project task prompts
|   |-- submission1/
|   |   |-- 1_database_task.md             # Original database creation task
|   |   |-- 2_analytical_dataset_task.md   # Original analytical dataset task
|   |   |-- 3_data_preparation_task.md     # Original cleaning task
|   |   `-- 6-automated_report_task.md     # Original PDF reporting task
|   |-- submission2/
|   |   |-- submission2_01_data_loading_task.md            # Loading refactor task
|   |   |-- submission2_02_database_task.md                # Database refactor task
|   |   |-- submission2_03_analytical_dataset_task.md      # Analytical refactor task
|   |   |-- submission2_04_data_cleaning_task.md           # Cleaning class task
|   |   `-- submission2_05_integration_validation_task.md # Integration and documentation task
|   `-- submission3/
|       |-- submission3_02_pytest_task.md                 # Preparation unit testing task
|       |-- submission3_03_package_imports_task.md        # Imports and type hints task
|       `-- submission3_05_documentation_dependencies_task.md # README and dependencies task
|-- tests/
|   |-- test_data_loading.py              # CSV loading and source validation tests
|   |-- test_database.py                  # Database creation and reading tests
|   |-- test_analytical_dataset.py         # Analytical joins and skills coverage tests
|   |-- test_data_cleaning.py              # Cleaning rules and DataCleaner tests
|   |-- test_preparation_pytest.py        # Twelve pytest-style preparation tests
|   |-- test_nongraphical_analysis.py      # EDA table and NonGraphicalAnalyzer tests
|   |-- test_application.py                # Entry-point failure-handling tests
|   `-- test_reporting.py                 # Report analysis and generation tests
|-- .gitignore                            # Files excluded from version control
|-- pyproject.toml                        # Installable data_preparation and reporting packages
|-- environment.yml                       # Conda environment and dependencies
`-- README.md                             # Setup, architecture, and usage guide
```

### 🧩 Reporting Architecture

`generate_report.py` is a small compatibility launcher for `reporting.cli.main()`. The typed entry point creates a `ReportGenerator` and calls `generate()`; importing the package does not generate files. Root-level `pyproject.toml` maps the importable `reporting` package to `05-Report/reporting`, so an editable installation supports standard imports without changing `sys.path` in reporting code or its tests.

- `analysis.py` loads and validates the cleaned CSV and calculates statistics and findings without cleaning or replacing data.
- `charts.py` provides four reusable plotting functions with the original chart design.
- `report.py` defines `ReportGenerator`: its constructor stores `_data_file` and `_output_dir`, and `generate()` coordinates reporting. `_write_pdf()` delegates to `_write_dataset_summary()`, `_write_summary_statistics()`, `_add_chart_page()`, `_write_findings()`, and `_save_pdf()`. These typed, documented methods preserve the original six-page layout. Underscores mark internal implementation details by convention.
- The PDF uses `fpdf2==2.8.9`. Explicit `new_x` and `new_y` cursor positions preserve line breaks when moving between report sections.
- Functions and methods have type hints and docstrings. Missing or unusable input and output failures produce descriptive errors, and a failed reporting stage stops the application.

The report preserves the first submission's calculations and analytical limitations. It does not treat missing skills as proof that a job requires no skills.

### Data Preparation Architecture

The `data_preparation` package organizes the preparation work into reusable modules:

- `loading.py`: reads the source CSV files.
- `validation.py`: checks required datasets, columns, and unique keys.
- `database.py`: creates the SQLite database and reads its tables.
- `analytical.py`: combines the datasets into one row per job and summarizes skills.
- `cleaning.py`: contains `DataCleaner`, which removes exact duplicates, standardizes labels, converts numeric values, and handles invalid values.

`DataCleaner` stores input and output paths in its constructor. Its `run()` method reads, cleans, and saves the data. Its `clean_dataframe()` method cleans a copy of a supplied DataFrame without reading or writing files. Names beginning with `_` indicate internal attributes and methods.

The preparation scripts call these functions and methods in sequence. The cleaned CSV is then used by EDA and reporting. Missing skill matches stay missing; they do not mean that a job requires no skills.

### Non-Graphical EDA Architecture

Ruben's `04_EDA/nongraphical` package calculates the descriptive tables. `nongraphical_analysis.py` is a small launcher with a `main()` function and an execution guard; importing it or the package reads and writes no files.

- `tables.py` holds one function per calculation: missing values, numeric summaries, category counts, salary by group, cross-tabulations, correlations, and skill counts. Each takes a DataFrame and returns a new table without printing or file access, so other stages can reuse them. `prepare_data(df)` checks the required columns with `data_preparation`'s `validate_required_columns` and returns a copy with the salary midpoint, ordered labels, and matched-skills flag. `build_tables(df)` returns all nine tables by name.
- `analyzer.py` defines `NonGraphicalAnalyzer(input_path, output_dir)`. Its constructor stores `_input_path` and `_output_dir` without reading files. `run()` loads the cleaned CSV, prints the ten console sections, saves the tables, and returns them; `load_data()` and `save_tables()` handle the files. Underscores mark internal attributes and methods by convention.
- A missing or unreadable cleaned CSV, missing columns, an empty dataset, or an output failure produces a descriptive message and a nonzero exit status, which stops the application.

The calculations are unchanged: on the included cleaned data, the nine CSV tables and the console output are identical to those of the earlier single-script version. Skill frequencies describe jobs with a skill match only and do not mean that unmatched jobs require no skills.

To run only this stage from the repository root:

```bash
python 04_EDA/nongraphical_analysis.py
```

This requires an existing `03_Data_Cleaning/clean_data.csv` and replaces the nine tables in `04_EDA/output/`.

## 🧪 Testing

From the repository root, after activating the Conda environment and installing the project in editable mode, run all unittest tests:

```bash
python -m unittest discover -s tests -v
```

To run only the reporting tests:

```bash
python -m unittest discover -s tests -p "test_reporting.py" -v
```

The separate pytest-style preparation tests can be run with:

```bash
python -m pytest -v
python -m pytest tests/test_preparation_pytest.py -v
```

The tests cover successful, boundary, and invalid inputs across data loading, database operations, analytical joins, cleaning, non-graphical EDA, application failure handling, and PDF reporting. Tests use temporary outputs or mocks where appropriate, though some baseline tests read the included cleaned CSV.

### Git Bash Temporary-Folder Errors

If pytest encounters a temporary-folder permission error in Git Bash on Windows, run:

```bash
python -m pytest tests/test_preparation_pytest.py -v --basetemp="$HOME/pytest-temp-cop3045"
```

Use that temporary folder only for pytest; pytest may clear it before running tests.

### Integration Verification

In the separate Python 3.14.7 / fpdf2 2.8.9 testing environment, **89 unittest tests passed**, including **22 reporting tests** and five focused PDF-section tests. The seven-stage application also completed in an isolated project copy using the original raw data. The PDF contained six pages with matching analytical text and findings, and the four report charts matched the legacy baseline at the pixel level. These checks were performed before merging; changes to the combined `pyproject.toml` should be verified again after resolution.

The verification also confirmed that `reporting` can be imported without manually changing `sys.path` and can be run using `python -m reporting.cli` after the editable installation. The source repository's generated files were not changed by the isolated integration test.

The clean environment was prepared through separate Conda and pip installation steps rather than a single uninterrupted creation command. Direct dependency pins are not a complete transitive lockfile or a guarantee across operating systems. A Seaborn/Matplotlib deprecation warning remains nonfatal.

To reproduce the full workflow yourself, run `python Application/main.py` and confirm all seven stages complete and a six-page PDF and four report charts appear. **Use a separate project copy if you need to preserve existing generated database, CSV, image, or PDF files.**

## 👥 Team Collaboration

This project was developed collaboratively by four students as part of a university programming course.

The project brings together multiple stages of the data science workflow, from collecting and preparing datasets to analyzing results and generating a report.

Each component contributes to the overall pipeline, demonstrating how separate tasks can be integrated into a complete data analysis project.

* **Nicolas Cava** — Data cleaning and preparation.
* **Ruben Barndzhian** — Non-graphical exploratory data analysis.
* **Dawid Hunicz** — Graphical exploratory data analysis.
* **Oliver Hernández** — Automated PDF reporting and application integration.

## 🎓 Academic Information

* Institution: Florida International University (FIU)
* Course: COP 3045 — Fall 2026
* Project: AI & Data Science Job Market Analysis
* Team size: 4 students

⸻

💗 Data tells a story. Good analysis helps us understand it. ✨

Built collaboratively with Python, teamwork, and a little bit of data magic. 🪄
