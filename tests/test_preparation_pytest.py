"""Small pytest examples for validation, analytical joins, and cleaning."""

from pathlib import Path

import pandas as pd
from pandas.testing import assert_frame_equal
import pytest

from data_preparation import (
    DataCleaner,
    build_analytical_dataset,
    validate_unique_keys,
)


def analytical_sources() -> dict[str, pd.DataFrame]:
    """Build two jobs with title, country, and repeated skill records."""
    return {
        "ai_jobs": pd.DataFrame({
            "job_id": ["J2", "J1"],
            "job_title": ["Analyst", "Analyst"],
            "country": ["USA", "USA"],
            "posted_year": [2026, 2025],
            "salary_min_usd": [100, 200],
        }),
        "job_title_mapping": pd.DataFrame({
            "job_title": ["Analyst"], "standardized_title": ["Data Analyst"],
        }),
        "country_ai_trends": pd.DataFrame({
            "country": ["USA", "USA"], "year": [2025, 2026],
            "total_ai_jobs": [10, 20],
        }),
        "skills_demand": pd.DataFrame({
            "job_id": ["J2", "J2", "J2", "J1"],
            "skill": ["SQL", "Python", "SQL", "Excel"],
        }),
        "data_dictionary": pd.DataFrame({"description": ["Reference only"]}),
    }


def cleaning_input() -> pd.DataFrame:
    """Build four complete rows using the cleaner's required string dtypes."""
    return pd.DataFrame({
        "job_id": ["J1", "J2", "J3", "J4"],
        "job_title": ["Data Analyst"] * 4,
        "country": ["USA"] * 4,
        "experience_level": ["Entry"] * 4,
        "remote_type": ["Remote"] * 4,
        "salary_min_usd": ["100"] * 4,
        "salary_max_usd": ["200"] * 4,
        "min_experience_years": ["0"] * 4,
        "posted_year": ["2026"] * 4,
        "country_total_ai_jobs": ["1000"] * 4,
        "country_avg_salary_usd": ["150"] * 4,
        "country_remote_percentage": ["50"] * 4,
        "skills": [None] * 4,
    }, dtype="string")


def test_unique_keys_accepts_valid_ids() -> None:
    # Arrange
    jobs = pd.DataFrame({"job_id": ["J1", "J2"]})

    # Act
    result = validate_unique_keys(jobs, "ai_jobs", ["job_id"])

    # Assert: successful validation returns None.
    assert result is None


def test_unique_keys_accepts_empty_table() -> None:
    # Arrange
    jobs = pd.DataFrame({"job_id": pd.Series(dtype="string")})

    # Act
    result = validate_unique_keys(jobs, "ai_jobs", ["job_id"])

    # Assert
    assert result is None


def test_unique_keys_rejects_null_ids() -> None:
    # Arrange
    jobs = pd.DataFrame({"job_id": ["J1", None]})

    # Act and Assert
    with pytest.raises(ValueError, match="ai_jobs.*non-null, unique"):
        validate_unique_keys(jobs, "ai_jobs", ["job_id"])


def test_unique_keys_rejects_duplicate_ids() -> None:
    # Arrange
    jobs = pd.DataFrame({"job_id": ["J1", "J1"]})

    # Act and Assert
    with pytest.raises(ValueError, match="ai_jobs.*non-null, unique"):
        validate_unique_keys(jobs, "ai_jobs", ["job_id"])


def test_analytical_dataset_combines_sources_and_unique_skills() -> None:
    # Arrange
    sources = analytical_sources()

    # Act
    result = build_analytical_dataset(sources)

    # Assert: preserve job order and values without multiplying jobs.
    assert result["job_id"].tolist() == ["J2", "J1"]
    assert result["job_id"].is_unique
    assert result["standardized_title"].tolist() == ["Data Analyst", "Data Analyst"]
    assert result["country_total_ai_jobs"].tolist() == [20, 10]
    assert result["skills"].tolist() == ["Python; SQL", "Excel"]
    assert_frame_equal(result[list(sources["ai_jobs"].columns)], sources["ai_jobs"])
    assert "description" not in result.columns


def test_analytical_dataset_retains_unmatched_jobs() -> None:
    # Arrange: similar-looking IDs are not exact matches.
    sources = analytical_sources()
    sources["ai_jobs"].loc[1, "job_title"] = "Unknown Role"
    sources["ai_jobs"].loc[1, "country"] = "Canada"
    sources["skills_demand"].loc[3, "job_id"] = " J1"

    # Act
    result = build_analytical_dataset(sources)

    # Assert
    assert result["job_id"].tolist() == ["J2", "J1"]
    assert pd.isna(result.loc[1, "standardized_title"])
    assert pd.isna(result.loc[1, "country_total_ai_jobs"])
    assert pd.isna(result.loc[1, "skills"])


def test_analytical_dataset_rejects_missing_columns() -> None:
    # Arrange
    sources = analytical_sources()
    sources["skills_demand"] = sources["skills_demand"].drop(columns="skill")

    # Act and Assert
    with pytest.raises(ValueError, match="skills_demand.*skill"):
        build_analytical_dataset(sources)


def test_analytical_dataset_rejects_duplicate_lookup_keys() -> None:
    # Arrange
    sources = analytical_sources()
    titles = sources["job_title_mapping"]
    sources["job_title_mapping"] = pd.concat([titles, titles], ignore_index=True)

    # Act and Assert
    with pytest.raises(ValueError, match="job_title_mapping.*non-null, unique"):
        build_analytical_dataset(sources)


def test_cleaning_normalizes_values_without_changing_input(tmp_path: Path) -> None:
    # Arrange
    data = cleaning_input()
    data.loc[0, "job_title"] = " data analyst "
    data.loc[0, "country"] = " usa "
    data.loc[0, "experience_level"] = " entry "
    data.loc[0, "remote_type"] = " hybrid "
    before = data.copy(deep=True)
    cleaner = DataCleaner(tmp_path / "input.csv", tmp_path / "output.csv")

    # Act
    result = cleaner.clean_dataframe(data)

    # Assert
    assert result.loc[0, "job_title"] == "Data Analyst"
    assert result.loc[0, "country"] == "USA"
    assert result.loc[0, "experience_level"] == "Entry"
    assert result.loc[0, "remote_type"] == "Hybrid"
    assert result.loc[0, "salary_min_usd"] == 100.0
    assert str(result["salary_min_usd"].dtype) == "Float64"
    assert_frame_equal(data, before)


def test_cleaning_preserves_year_boundaries_and_zero_experience(tmp_path: Path) -> None:
    # Arrange
    data = cleaning_input()
    data["posted_year"] = pd.Series(["2020", "2026", "2019", "2027"], dtype="string")
    cleaner = DataCleaner(tmp_path / "input.csv", tmp_path / "output.csv")

    # Act
    result = cleaner.clean_dataframe(data)

    # Assert
    assert result["posted_year"].iloc[:2].tolist() == [2020, 2026]
    assert result["posted_year"].iloc[2:].isna().all()
    assert str(result["posted_year"].dtype) == "Int64"
    assert result["min_experience_years"].tolist() == [0.0] * 4


def test_cleaning_rejects_conflicting_job_ids(tmp_path: Path) -> None:
    # Arrange: rows share an ID but differ in salary, so they are not exact duplicates.
    data = cleaning_input()
    data.loc[1, "job_id"] = "J1"
    data.loc[1, "salary_min_usd"] = "150"
    cleaner = DataCleaner(tmp_path / "input.csv", tmp_path / "output.csv")

    # Act and Assert
    with pytest.raises(ValueError, match="missing or conflicting job IDs"):
        cleaner.clean_dataframe(data)


def test_cleaning_masks_invalid_numeric_values(tmp_path: Path) -> None:
    # Arrange
    data = cleaning_input()
    data["salary_min_usd"] = pd.Series(["bad", "-1", "300", "inf"], dtype="string")
    data.loc[0, "min_experience_years"] = "-1"
    cleaner = DataCleaner(tmp_path / "input.csv", tmp_path / "output.csv")

    # Act
    result = cleaner.clean_dataframe(data)

    # Assert: reversed ranges lose both bounds; other valid upper bounds remain.
    assert result["salary_min_usd"].isna().all()
    assert pd.isna(result.loc[2, "salary_max_usd"])
    assert result.loc[[0, 1, 3], "salary_max_usd"].tolist() == [200.0] * 3
    assert pd.isna(result.loc[0, "min_experience_years"])
