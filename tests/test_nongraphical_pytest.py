"""Pytest examples for non-graphical EDA: normal, boundary, and invalid inputs."""

from pathlib import Path
import warnings

import pandas as pd
import pytest

from nongraphical import NonGraphicalAnalyzer, build_tables, prepare_data
from nongraphical.tables import (
    matched_skills_mask, numeric_summary, ordered_category, pair_correlation,
)

HEADING_RULE = "=" * 72
# Each report section: its method, its heading, and the inputs the method needs.
SECTIONS = [
    ("_print_missing_values", "2. Missing values", ("tables",)),
    ("_print_numeric_summary", "3. Numeric summaries", ("df", "tables")),
    ("_print_category_counts", "4. Category counts", ("df",)),
    ("_print_salary_by_group", "5. Salary and experience by group", ("tables",)),
    ("_print_experience_by_remote", "6. Experience level by remote type", ("tables",)),
    ("_print_remote_share", "7. Remote share by country", ("tables",)),
    ("_print_correlations", "8. Numeric correlations", ("df", "tables")),
    ("_print_skills", "9. Matched skills", ("df", "tables")),
]


def cleaned_jobs() -> pd.DataFrame:
    """Build four complete jobs; salary midpoints are 150, 400, 300, and 600."""
    return pd.DataFrame({
        "job_id": ["J1", "J2", "J3", "J4"],
        "experience_level": ["Entry", "Senior", "Mid", "Senior"],
        "remote_type": ["Remote", "Onsite", "Remote", "Hybrid"],
        "country": ["USA", "USA", "UK", "UK"],
        "company_type": ["Startup", "MNC", "Startup", "MNC"],
        "company_size": ["Small", "Large", "Small", "Large"],
        "industry": ["Tech", "Tech", "Finance", "Finance"],
        "employment_type": ["Full-time"] * 4,
        "role_category": ["Analytics", "Engineering", "Analytics", "Engineering"],
        "posted_year": [2024, 2025, 2025, 2026],
        "salary_min_usd": [100.0, 300.0, 200.0, 500.0],
        "salary_max_usd": [200.0, 500.0, 400.0, 700.0],
        "min_experience_years": [0, 5, 2, 7],
        "country_total_ai_jobs": [10, 10, 20, 20],
        "country_avg_salary_usd": [250.0, 250.0, 450.0, 450.0],
        "country_remote_percentage": [50.0, 50.0, 40.0, 40.0],
        "skills": ["Python; SQL", None, "SQL", None],
    })


# prepare_data: derived columns and input validation


def test_prepare_data_calculates_salary_midpoint() -> None:
    # Arrange
    jobs = cleaned_jobs()

    # Act
    prepared = prepare_data(jobs)

    # Assert
    assert prepared["salary_midpoint_usd"].tolist() == [150.0, 400.0, 300.0, 600.0]


def test_prepare_data_keeps_job_when_one_salary_bound_is_missing() -> None:
    # Arrange
    jobs = cleaned_jobs()
    jobs.loc[0, "salary_max_usd"] = None

    # Act
    prepared = prepare_data(jobs)

    # Assert: the job stays, but it has no midpoint instead of a guessed one.
    assert len(prepared) == 4
    assert pd.isna(prepared.loc[0, "salary_midpoint_usd"])
    assert prepared.loc[1:, "salary_midpoint_usd"].tolist() == [400.0, 300.0, 600.0]


def test_prepare_data_accepts_numeric_column_with_no_values() -> None:
    # Arrange
    jobs = cleaned_jobs()
    jobs["country_avg_salary_usd"] = float("nan")

    # Act
    summary = numeric_summary(prepare_data(jobs)).set_index("column")

    # Assert
    assert summary.loc["country_avg_salary_usd", "count"] == 0
    assert summary.loc["country_avg_salary_usd", "missing"] == 4


@pytest.mark.parametrize(
    "values",
    [["100", "unknown", "200", "500"], [True, False, True, False]],
    ids=["text", "true_false"],
)
def test_prepare_data_rejects_non_numeric_salary(values: list[object]) -> None:
    # Arrange
    jobs = cleaned_jobs()
    jobs["salary_min_usd"] = values

    # Act and Assert
    with pytest.raises(ValueError, match=r"non-numeric values.*\['salary_min_usd'\]"):
        prepare_data(jobs)


# ordered_category: label order


def test_ordered_category_uses_known_order() -> None:
    # Arrange
    levels = pd.Series(["Senior", "Entry", "Mid"])

    # Act
    result = ordered_category(levels, ["Entry", "Mid", "Senior"])

    # Assert
    assert list(result.categories) == ["Entry", "Mid", "Senior"]
    assert result.ordered


def test_ordered_category_keeps_unexpected_labels_after_known_ones() -> None:
    # Arrange: "Mid" and "Senior" never appear; "Lead" and "Intern" are unexpected.
    levels = pd.Series(["Lead", "Entry", None, "Intern"])

    # Act
    result = ordered_category(levels, ["Entry", "Mid", "Senior"])

    # Assert
    assert list(result.categories) == ["Entry", "Intern", "Lead"]
    assert pd.isna(result[2])


def test_ordered_category_accepts_all_missing_labels() -> None:
    # Arrange
    levels = pd.Series([None, None], dtype="object")

    # Act
    result = ordered_category(levels, ["Entry", "Mid", "Senior"])

    # Assert
    assert list(result.categories) == []
    assert result.isna().all()


# matched_skills_mask: which jobs have a skill match


def test_matched_skills_mask_ignores_blank_and_missing_skills() -> None:
    # Arrange
    skills = pd.Series(["Python; SQL", "   ", "", None])

    # Act
    result = matched_skills_mask(skills)

    # Assert
    assert result.tolist() == [True, False, False, False]


# pair_correlation: jobs used and coefficient


def test_pair_correlation_for_a_straight_line() -> None:
    # Arrange
    data = pd.DataFrame({"years": [1, 2, 3], "salary": [10.0, 20.0, 30.0]})

    # Act
    jobs_used, coefficient = pair_correlation(data, "years", "salary")

    # Assert
    assert jobs_used == 3
    assert coefficient == pytest.approx(1.0)


def test_pair_correlation_skips_jobs_missing_either_value() -> None:
    # Arrange: only the first, second, and last rows have both values.
    data = pd.DataFrame({
        "years": [1, 2, 3, None, 5],
        "salary": [50.0, 40.0, None, 20.0, 10.0],
    })

    # Act
    jobs_used, coefficient = pair_correlation(data, "years", "salary")

    # Assert
    assert jobs_used == 3
    assert coefficient == pytest.approx(-1.0)


def test_pair_correlation_is_undefined_for_one_job() -> None:
    # Arrange
    data = pd.DataFrame({"years": [1, None], "salary": [10.0, 20.0]})

    # Act: any warning becomes an error, so the result must come back quietly.
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        jobs_used, coefficient = pair_correlation(data, "years", "salary")

    # Assert
    assert jobs_used == 1
    assert pd.isna(coefficient)


# NonGraphicalAnalyzer: one method per report section


@pytest.mark.parametrize("method, title, inputs", SECTIONS)
def test_section_prints_only_its_own_heading(
    method: str, title: str, inputs: tuple[str, ...],
    capsys: pytest.CaptureFixture[str],
) -> None:
    # Arrange
    prepared = prepare_data(cleaned_jobs())
    available = {"df": prepared, "tables": build_tables(prepared)}
    analyzer = NonGraphicalAnalyzer(Path("unused.csv"), Path("unused"))

    # Act
    getattr(analyzer, method)(*(available[name] for name in inputs))

    # Assert: a heading is its title between two rule lines.
    printed = capsys.readouterr().out
    assert printed.startswith(f"\n{HEADING_RULE}\n{title}\n{HEADING_RULE}\n")
    assert printed.count(HEADING_RULE) == 2


def test_report_prints_sections_without_touching_files(
    tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    # Arrange
    prepared = prepare_data(cleaned_jobs())
    analyzer = NonGraphicalAnalyzer(tmp_path / "missing.csv", tmp_path / "output")

    # Act
    analyzer._print_report(prepared, build_tables(prepared))

    # Assert: sections 2-9 appear once each, in order, and nothing is written.
    printed = capsys.readouterr().out
    positions = [printed.index(f"\n{title}\n") for _, title, _ in SECTIONS]
    assert positions == sorted(positions)
    assert printed.count(HEADING_RULE) == 2 * len(SECTIONS)
    assert list(tmp_path.iterdir()) == []


def test_run_prints_ten_sections_in_order(
    tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    # Arrange
    input_path = tmp_path / "clean_data.csv"
    cleaned_jobs().to_csv(input_path, index=False)

    # Act
    NonGraphicalAnalyzer(input_path, tmp_path / "output").run()

    # Assert
    headings = [
        line for line in capsys.readouterr().out.splitlines()
        if line[:1].isdigit() and ". " in line[:4]
    ]
    assert [heading.split(". ")[0] for heading in headings] == [
        str(number) for number in range(1, 11)
    ]


def test_run_completes_for_a_single_job(
    tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    # Arrange: one job is the smallest dataset the analysis accepts.
    input_path = tmp_path / "clean_data.csv"
    cleaned_jobs().iloc[[0]].to_csv(input_path, index=False)
    output_dir = tmp_path / "output"

    # Act
    tables = NonGraphicalAnalyzer(input_path, output_dir).run()

    # Assert: all nine tables are saved; a correlation cannot be calculated.
    printed = capsys.readouterr().out
    assert len(list(output_dir.glob("*.csv"))) == 9
    assert tables["experience_by_remote_counts"].loc["All", "All"] == 1
    assert "Jobs used for experience-to-salary correlation: 1. Coefficient: nan." in printed


def test_correlation_section_reports_jobs_actually_used(
    capsys: pytest.CaptureFixture[str],
) -> None:
    # Arrange: one job has no salary midpoint, so three jobs can be correlated.
    jobs = cleaned_jobs()
    jobs.loc[0, "salary_min_usd"] = None
    prepared = prepare_data(jobs)
    analyzer = NonGraphicalAnalyzer(Path("unused.csv"), Path("unused"))

    # Act
    analyzer._print_correlations(prepared, build_tables(prepared))

    # Assert
    printed = capsys.readouterr().out
    assert "Jobs used for experience-to-salary correlation: 3." in printed


def test_skills_section_handles_no_matched_skills(
    capsys: pytest.CaptureFixture[str],
) -> None:
    # Arrange
    jobs = cleaned_jobs()
    jobs["skills"] = None
    prepared = prepare_data(jobs)
    analyzer = NonGraphicalAnalyzer(Path("unused.csv"), Path("unused"))

    # Act
    analyzer._print_skills(prepared, build_tables(prepared))

    # Assert: no match is reported as a count, not as "no skills required".
    printed = capsys.readouterr().out
    assert "Jobs with matched skills: 0 of 4." in printed
    assert "do not mean unmatched jobs require no skills" in printed


def test_run_rejects_text_in_numeric_column_before_saving(tmp_path: Path) -> None:
    # Arrange
    jobs = cleaned_jobs().astype({"salary_max_usd": "object"})
    jobs.loc[1, "salary_max_usd"] = "unknown"
    input_path = tmp_path / "clean_data.csv"
    jobs.to_csv(input_path, index=False)
    output_dir = tmp_path / "output"

    # Act and Assert
    with pytest.raises(ValueError, match=r"non-numeric values.*\['salary_max_usd'\]"):
        NonGraphicalAnalyzer(input_path, output_dir).run()
    assert not output_dir.exists()
