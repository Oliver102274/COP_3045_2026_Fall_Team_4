# COP_3045_2026_Fall_Team_4
✨ AI & Data Science Job Market Analysis 🤖

Turning job market data into insights about the future of AI and data science careers. 📊💼

⸻

🌷 About the Project

The AI & Data Science Job Market Analysis is a collaborative project developed by a team of four students at Florida International University (FIU) for COP 3045.

The project explores the AI and data science job market through data collection, database development, data cleaning, exploratory data analysis, visualization, and automated reporting.

By transforming raw datasets into structured analytical outputs, the project demonstrates how Python and data science tools can help organize information and explore employment trends.

🎯 Project Objectives

* 📥 Collect and consolidate job market datasets.
* 🧹 Clean and prepare data for analysis.
* 🗄️ Build a database and analytical dataset.
* 🔎 Perform exploratory data analysis (EDA).
* 📊 Visualize patterns and distributions in the data.
* 📝 Generate an automated PDF report.

⚙️ Project Workflow

1. 📂 Raw Data
2. 📥 Data Collection & Consolidation
3. 🗄️ Database & Analytical Dataset
4. 🧹 Data Cleaning & Preparation
5. 🔎 Exploratory Data Analysis
6. 📈 Visualizations & Automated Reporting
7. ✨ Final Project Report

📊 What We Explore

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

🛠️Tech Stack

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
- 📝 **FPDF:** Automated PDF report generation.
- 🌱 **Conda:** Python environment and dependency management.
- 🔄 **Git & GitHub:** Version control and team collaboration.

*Built collaboratively by a team of four FIU students. 💗*

Key concepts in practice:

* CSV data handling and consolidation across related datasets
* Data cleaning and transformation before analysis
* Connecting individual scripts into a reproducible workflow

📁 Repository Structure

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
|-- data_preparation/                     # Reusable data preparation package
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
|   `-- submission2/
|       |-- submission2_01_data_loading_task.md            # Loading refactor task
|       |-- submission2_02_database_task.md                # Database refactor task
|       |-- submission2_03_analytical_dataset_task.md      # Analytical refactor task
|       |-- submission2_04_data_cleaning_task.md           # Cleaning class task
|       `-- submission2_05_integration_validation_task.md # Integration and documentation task
|-- tests/
|   |-- test_data_loading.py              # CSV loading and source validation tests
|   |-- test_database.py                  # Database creation and reading tests
|   |-- test_analytical_dataset.py         # Analytical joins and skills coverage tests
|   |-- test_data_cleaning.py              # Cleaning rules and DataCleaner tests
|   |-- test_nongraphical_analysis.py      # EDA table and NonGraphicalAnalyzer tests
|   |-- test_application.py                # Entry-point failure-handling tests
|   `-- test_reporting.py                 # Report analysis and generation tests
|-- .gitignore                            # Files excluded from version control
|-- pyproject.toml                        # Installable reporting package configuration
|-- environment.yml                       # Conda environment and dependencies
`-- README.md                             # Setup, architecture, and usage guide
```

📈 Visualizations & Reporting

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

### 🧩 Reporting Architecture

`generate_report.py` is a small compatibility launcher for `reporting.cli.main()`. The typed entry point creates a `ReportGenerator` and calls `generate()`; importing the package does not generate files. Root-level `pyproject.toml` maps the importable `reporting` package to `05-Report/reporting`, so an editable installation supports standard imports without changing `sys.path` in reporting code or its tests.

- `analysis.py` loads and validates the cleaned CSV and calculates statistics and findings without cleaning or replacing data.
- `charts.py` provides four reusable plotting functions with the original chart design.
- `report.py` defines `ReportGenerator`: its constructor stores `_data_file` and `_output_dir`, and `generate()` coordinates reporting. `_write_pdf()` delegates to `_write_dataset_summary()`, `_write_summary_statistics()`, `_add_chart_page()`, `_write_findings()`, and `_save_pdf()`. These typed, documented methods preserve the original six-page layout. Underscores mark internal implementation details by convention.
- The PDF uses `fpdf2==2.8.9`. Explicit `new_x` and `new_y` cursor positions preserve line breaks when moving between report sections.
- Functions and methods have type hints and docstrings. Missing or unusable input and output failures produce descriptive errors, and a failed reporting stage stops the application.

The report preserves the first submission's calculations and analytical limitations. It does not treat missing skills as proof that a job requires no skills.

### Data Preparation Architecture

Nicolas's `data_preparation` package supplies reusable CSV loading, source validation, database creation, read-only table loading, analytical joins, and cleaning. The original stage scripts coordinate these operations; importing them does not run the workflow. Paths come from script locations, allowing direct execution from another working directory. The intentional imports after path setup use `# noqa: E402` where applicable.

Collection retains one row per job/skill match. The analytical dataset aggregates sorted unique skill names and retains one row per original job, including jobs without skills or lookup matches. Exact IDs are used without guessed corrections. Incomplete skills matches limit skills analysis; missing skills do not mean no skills are required.

`DataCleaner(input_path, output_path)` stores `_input_path` and `_output_path` without reading files. Its `run()` method loads, cleans, reports, and saves data; `clean_dataframe(df)` cleans a copy without file access and expects pandas string columns, matching `read_csv(dtype="string")`. Internal helper methods separate duplicate/ID checks, text normalization, numeric conversion, invalid-value rules, and summaries. Underscores mark internal attributes and methods by convention, demonstrating encapsulation.

Cleaning preserves missing values and exact nonblank IDs, rejects conflicting IDs, masks invalid salary/experience values, and retains whole-number posting years from 2020 through 2026. It does not calculate EDA measures or filter to the current year.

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

### Run Preparation Stages Individually

From the repository root with `cop3045` activated:

```bash
python 01_Data_Collection/data_collection.py
python 02_Database/instantiate_database.py
python 02_Database/create_analytical_dataset.py
python 03_Data_Cleaning/clean_data.py
```

Database creation reads the raw CSVs directly; analytical creation needs the database, and cleaning needs the analytical CSV. Running these commands replaces the corresponding generated outputs. Use a separate project copy to preserve existing outputs.

🚀 Getting Started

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
   python -m pip install --no-build-isolation -e .
   ```

4. Run the application

   From the repository root, run the complete workflow:

   ```bash
   python Application/main.py
   ```

   The final PDF is saved to `05-Report/project_report.pdf`.

### 🌱 Environment Notes

`environment.yml` pins the tested Python version, **3.14.7**, and direct package versions, including `ipykernel==7.3.0` and **fpdf2 2.8.9**. It uses the `defaults` and `conda-forge` channels, with pip for Matplotlib, Seaborn, and the tested setuptools build backend. **Do not install legacy `fpdf` alongside `fpdf2`: both use the `fpdf` import name.** The updated reporting code requires fpdf2.

The editable installation (`-e .`) makes `reporting` importable while keeping its source and data paths in this checkout. Run it from the repository root after creating the environment, and repeat it if you move the checkout. This application is intended to run from a source checkout with its datasets, rather than as a standalone wheel.

If you already have a `cop3045` environment, create a separate environment instead of updating it in place:

```bash
conda env create -f environment.yml -n cop3045-submission2
conda activate cop3045-submission2
python -m pip install --no-build-isolation -e .
```

Final reporting validation created a separate Conda environment with the declared Conda dependencies, installed the declared pip packages from downloaded wheels, and installed this checkout in editable mode. Tests ran with user-site packages disabled. Python 3.14.7 imported fpdf2 2.8.9, no legacy `fpdf` distribution was installed, and `pip check` passed. Existing working environments were not changed. Because of network/cache restrictions, creation was tested in these separate Conda and pip steps rather than one uninterrupted `conda env create` command. Exact direct-version pins are not a transitive lockfile or a guarantee for every operating system.

### 📝 Generate Only the PDF

After activating the environment, run from the repository root:

```bash
python 05-Report/generate_report.py
```

After the editable installation, the equivalent module command works from any working directory:

```bash
python -m reporting.cli
```

It reads and writes files in the installed source checkout, not the current working directory.

This requires an existing `03_Data_Cleaning/clean_data.csv`. Run the full application first if the cleaned file is missing or needs to be regenerated. Reporting writes the same PDF and four PNGs without rerunning collection, database creation, cleaning, or EDA. To launch from another directory, use the full path to either entry-point script; data paths are resolved from the script location.

### ✅ Run All Tests

From the repository root with the environment activated:

```bash
python -B -m unittest discover -s tests -v
```

All **89 tests passed** in the separate Python 3.14.7 / fpdf2 2.8.9 Conda environment. They cover loading, source validation, database operations, analytical joins and skills coverage, cleaning, non-graphical EDA, entry-point failure handling, and reporting. Reporting has 22 tests, including five focused tests for PDF sections, chart placement, six-page coordination, and saving. Import tests run outside the checkout without a `PYTHONPATH` override. Tests use temporary outputs or mocks; baseline tests read the included cleaned CSV. They do not run the full application or overwrite project outputs.

To run one preparation component, substitute its filename:

```bash
python -B -m unittest discover -s tests -p "test_data_cleaning.py" -v
```

### Integration Verification

The merged Tasks 1-4 were present and tested together. The verification ran the copied entry point as `"C:/Users/nmcav/anaconda3/envs/cop3045/python.exe" -B "<temporary-project>/Application/main.py"` from outside that copied project. It exited with status 0 after all seven stages. Starting without generated outputs produced five SQLite source tables, collection CSVs, 50,000-row/21-column analytical and cleaned CSVs, EDA tables, three EDA charts, four report charts, and a nonempty PDF. Both job-level CSVs matched the included baseline DataFrames, retained all original job IDs exactly once, and all original CSV/database/chart/PDF hashes remained unchanged.

Final reporting validation also ran all seven stages successfully in a separate source/raw-data copy using the new Conda environment. The fpdf2 PDF has exactly six pages. Extracted text matches the freshly generated legacy baseline on every page after whitespace normalization, including statistics, findings, and limitations. All four chart PNGs have identical pixels. All six PDF pages were rendered with Poppler and visually checked for clipping and overlap. The installed module command also succeeded from outside the copied project. Original repository outputs were left unchanged.

A Seaborn/Matplotlib deprecation warning about `vert` remains nonfatal; no teammate plotting code was changed. The local Poppler installation reported missing display fonts for Symbol and ArialUnicode, but rendered all pages successfully without visible missing text.

Entry-point tests additionally confirm that a failed stage prevents later stages and successful-completion messages, and that a missing final PDF returns failure. See Environment Notes for the exact scope of the separate-environment verification.

For the full integration check, run `python Application/main.py` and confirm all seven stages finish and the six-page PDF plus four report charts are produced. Use a separate project copy if you need to preserve existing generated files.

👥 Team Collaboration

This project was developed collaboratively by four students as part of a university programming course.

The project brings together multiple stages of the data science workflow, from collecting and preparing datasets to analyzing results and generating a report.

Each component contributes to the overall pipeline, demonstrating how separate tasks can be integrated into a complete data analysis project.

* **Nicolas Cava** — Data cleaning and preparation.
* **Ruben Barndzhian** — Non-graphical exploratory data analysis.
* **Dawid Hunicz** — Graphical exploratory data analysis.
* **Oliver Hernández** — Automated PDF reporting and application integration.

🎓 Academic Information

* Institution: Florida International University (FIU)
* Course: COP 3045 — Fall 2026
* Project: AI & Data Science Job Market Analysis
* Team size: 4 students

⸻

💗 Data tells a story. Good analysis helps us understand it. ✨

Built collaboratively with Python, teamwork, and a little bit of data magic. 🪄
