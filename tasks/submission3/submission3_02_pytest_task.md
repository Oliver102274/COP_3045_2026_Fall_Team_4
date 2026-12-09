# Submission 3, Task 2: Pytest Tests for Data Preparation

## Plan First

Review the existing code and tests, then propose a simple implementation plan. Do not change Python files or implement tests until I approve the plan.

## Goal

Add readable pytest-style unit tests for at least three functions or methods from my data preparation contribution. Preserve the existing application architecture, behavior, and tests.

Follow Module 10's style: small inputs, clearly named test functions, and Arrange–Act–Assert. Determine expected results independently of the implementation.

## Functions to Test

1. `validate_unique_keys()` in `data_preparation/validation.py`:
   - Normal: unique, non-null IDs are accepted.
   - Boundary: an empty DataFrame with the required key column is accepted.
   - Invalid: null or duplicate IDs raise `ValueError`.

2. `build_analytical_dataset()` in `data_preparation/analytical.py`:
   - Normal: related tables combine correctly, with sorted unique skills and one row per job.
   - Boundary: jobs without skills or lookup matches remain with missing values.
   - Invalid: missing required columns or duplicate lookup keys raise `ValueError`.

3. `DataCleaner.clean_dataframe()` in `data_preparation/cleaning.py`:
   - Normal: labels and numeric values are cleaned correctly without changing the input DataFrame.
   - Boundary: zero experience and whole-number years 2020 and 2026 remain valid; out-of-range years become missing.
   - Invalid: conflicting duplicate job IDs raise `ValueError`. Invalid numeric values become missing according to existing rules.

## Implementation After Approval

- Add `tests/test_preparation_pytest.py` with plain test functions beginning with `test_`.
- Review existing preparation tests first. Reuse their knowledge of input requirements while making the new tests independently understandable.
- Use standard `assert`, `pytest.raises()`, and pandas testing helpers where useful. Use `pytest.approx()` only if floating-point rounding matters.
- Prefer a small input-building helper over elaborate fixtures, parameterization, or mocks. Introduce those only if they clearly simplify the tests.
- Supply cleaning input with pandas string dtypes, matching the method's documented expectations.
- Keep tests independent and repeatable. Do not read the full project datasets or generate application outputs. Use `tmp_path` if a cleaner instance needs paths.
- Preserve all existing unittest tests; pytest can run them alongside the new tests.
- Do not edit production code to make a test pass. If a genuine defect or test-collection issue appears, explain it and propose a targeted fix for approval.
- Do not add Ruff as an environment dependency; editor checks use the existing VS Code extension.

## Verify

Use the `cop3045` environment and run from the repository root:

```bash
python -m pytest tests/test_preparation_pytest.py -v
python -m pytest -v
```

Report the actual results and any warnings or limitations. A failing test must be investigated to distinguish a bad expectation from an application defect.

Explain how to run one new test in the terminal for the presentation. Do not claim interactive debugging or full-application verification was completed by running unit tests.

## Boundaries and Devlog

Do not change application code, datasets, generated outputs, teammates' tests, README, or environment.yml in this task. Preserve existing local edits. Dependency and README review belong to a later task.

Do not commit, push, or open a pull request without my instruction.

After the approved tests are implemented and verified, append a short dated summary to `nicos_devlog.md`. Preserve its existing contents.
