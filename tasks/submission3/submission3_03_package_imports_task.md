# Submission 3, Task 3: Package Imports and Consistent Type Hints

## Plan First

Review the code and propose a simple plan before making changes. Wait for my approval before changing Python files, configuration, tests, or documentation.

## Goal

Address the professor's feedback that relates to my data preparation contribution:

- Improve package organization to avoid manual `sys.path` modifications.
- Apply type hints consistently, including the main application entry point.

Preserve the existing architecture, data rules, and complete application workflow. Keep the solution understandable for this course.

## Review

- `data_preparation/` and its public imports.
- Preparation scripts in `01_Data_Collection/`, `02_Database/`, and `03_Data_Cleaning/`.
- `Application/main.py` and the subprocess commands it uses.
- Preparation tests, including `tests/test_preparation_pytest.py`.
- Existing package configuration, `environment.yml`, and README commands.
- Teammates' EDA/reporting imports only to identify shared integration needs.

## Proposed Work After Approval

1. Identify manual path changes in my scripts and tests. Explain why they currently exist.
2. Compare simple standard approaches, such as installing the existing package in editable mode or using module entry points. Recommend one consistent approach and show the exact setup and run commands.
3. State which files and launch commands must change before implementation. Do not assume all numbered stage folders must be renamed.
4. Remove manual `sys.path` changes from my preparation scope using the approved approach. Do not replace them with `PYTHONPATH` requirements or other hidden path workarounds.
5. Preserve import-time behavior: importing packages or launchers must not read data, connect to databases, or generate outputs.
6. Review my main functions and methods for missing or inaccurate type hints. Add the correct return type to `Application/main.py`'s `main()` if still missing, without changing its behavior.
7. Adjust my tests and relevant setup/usage instructions only where required by the new import approach. Preserve existing test coverage and local edits.

If teammates' import changes are necessary, identify them in the plan and coordinate their scope before implementation. Do not silently refactor their packages. Distinguish removal of path changes in my contribution from removal across the whole application.

## Verification

- Use `cop3045`; do not install a new dependency or alter the environment without including that action in the approved plan.
- Verify the approved setup in an isolated copy/environment where practical, so imports do not succeed only because of the original checkout.
- Run my 12 pytest tests and the complete test suite using the approved import approach.
- Confirm the documented entry point works from the repository root. If direct file execution or launching from another directory is preserved, verify it explicitly; otherwise document the changed command before approval.
- Run the full application in a temporary project copy, ensuring imports resolve to that copy and not the original installed checkout. Verify all stages and PDF generation.
- Preserve existing project CSVs, database, charts, and PDF.
- Report actual results, diagnostics, and any remaining teammate-owned path adjustments. Pylance and Ruff extension results must be checked in VS Code; do not claim editor verification from pytest results alone.

## Boundaries

Do not change cleaning/analytical policies, chart behavior, PDF layout, or migrate `fpdf` to `fpdf2`. Splitting `_write_pdf()` and evaluating the PDF library belong to the reporting teammate.

Do not add Ruff as an environment dependency. Do not commit, push, or open a PR without my instruction.

After implementation and verification, append a short dated summary to `nicos_devlog.md`. Keep historical entries intact. Interactive debugging, final documentation review, and final integration remain separate tasks.
