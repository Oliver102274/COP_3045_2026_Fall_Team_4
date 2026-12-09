# Submission 3, Task 5: README and Dependency Review

## Plan First

Review the current project, then propose a simple plan. Wait for my approval before changing README, dependencies, packaging, tests, or application code.

## Goal

Bring the existing root README and environment.yml into agreement with the final submission requirements and my data preparation changes. Preserve the team's architecture and functionality.

## Work After Approval

1. Confirm README clearly covers project overview, installation, usage, project structure, and testing, using real paths and commands.
2. Keep Conda setup and editable installation of `data_preparation` as separate steps. Explain when installation must be repeated.
3. Make `python -m pytest` the primary full-suite testing command. Include the command for only my 12 tests and a Git Bash workaround for the observed temporary-directory permissions issue:

   ```bash
   python -m pytest tests/test_preparation_pytest.py -v --basetemp="$HOME/pytest-temp-cop3045"
   ```

   Explain that the dedicated base directory is cleared by pytest; do not use a directory containing personal files.
4. Correct stale test counts and conflicting verification statements. Separate previous verification from results obtained in this task; never claim live debugging or clean-environment creation without evidence.
5. Update the repository structure for actual source/test/task files. Use short descriptions, without personal attribution or the devlog in the tree.
6. Review current imports, installed versions in cop3045, environment.yml, and pyproject.toml. Confirm pytest and setuptools are declared. Change dependencies only for an evidenced mismatch or omission; do not export unrelated machine packages.
7. Preserve the current PDF dependency unless the reporting teammate has already migrated it. Do not install legacy fpdf and fpdf2 together or migrate reporting code in this task.
8. Keep existing skills-coverage and dataset-attribution limitations. Consolidate repeated setup instructions where useful and keep explanations beginner-friendly.

## Verification

- Run my tests and the full pytest suite in cop3045 using a dedicated temporary base directory. Preserve existing outputs and local edits.
- Verify package import location and documented command syntax. Do not rerun the entire application just for documentation unless required by a discovered issue and included in the approved plan; final integration is a separate step.
- Identify whether an isolated fresh-environment setup check is practical. Include any environment creation, installs, or network access in the plan before attempting them. A dependency audit is not proof of clean-environment reproducibility.
- Review Markdown structure, links, file paths, and the final diff. List remaining manual checks and warnings honestly.

## Boundaries and Devlog

Likely changes: README.md, evidence-supported environment.yml corrections, and a short dated nicos_devlog.md entry. Do not change application code, test behavior, teammates' packages, PDF layout, or analytical rules. Keep the existing tests and architecture.

Do not add requirements.txt or install Ruff; use the existing environment file and VS Code extension. Do not commit, push, or open PRs without my instruction.

Interactive debugging rehearsal and recording remain pending. GitHub collaboration and all team members' video participation must be confirmed separately.
