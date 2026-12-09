"""Unit tests for EDA chart functions in reporting.charts."""

import os
from pathlib import Path
import sys

os.environ.setdefault("MPLBACKEND", "Agg")

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = PROJECT_ROOT / "05-Report"
if str(REPORT_DIR) not in sys.path:
    sys.path.insert(0, str(REPORT_DIR))

import pandas as pd
import pytest

from reporting.charts import (
    generate_eda_charts,
    plot_overall_salary_distribution,
    plot_salary_by_years_experience,
    plot_salary_range_by_experience,
)


def _sample_salary_df() -> pd.DataFrame:
    """Create a small valid DataFrame covering columns used by EDA salary charts."""
    return pd.DataFrame(
        {
            "experience_level": ["Entry", "Mid", "Senior", "Entry", "Mid", "Senior"],
            "min_experience_years": [0, 2, 5, 1, 3, 7],
            "salary_min_usd": [50000.0, 80000.0, 120000.0, 55000.0, 85000.0, 130000.0],
            "salary_max_usd": [75000.0, 110000.0, 160000.0, 80000.0, 115000.0, 175000.0],
        }
    )


def test_plot_salary_range_by_experience_normal(tmp_path: Path) -> None:
    df = _sample_salary_df()
    out_file = plot_salary_range_by_experience(df, tmp_path)

    assert out_file == tmp_path / "salary_range_by_experience.png"
    assert out_file.exists()
    assert out_file.stat().st_size > 0


def test_plot_salary_range_by_experience_boundary_single_row(tmp_path: Path) -> None:
    single_row = _sample_salary_df().iloc[[0]].copy()
    out_file = plot_salary_range_by_experience(single_row, tmp_path)

    assert out_file.exists()
    assert out_file.stat().st_size > 0


def test_plot_salary_range_by_experience_invalid_empty_and_missing_col(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="non-empty"):
        plot_salary_range_by_experience(pd.DataFrame(), tmp_path)

    missing_col_df = _sample_salary_df().drop(columns=["salary_max_usd"])
    with pytest.raises(ValueError, match="missing required columns"):
        plot_salary_range_by_experience(missing_col_df, tmp_path)


def test_plot_salary_by_years_experience_normal_and_boundary(tmp_path: Path) -> None:
    df = _sample_salary_df()
    out_file = plot_salary_by_years_experience(df, tmp_path)
    assert out_file == tmp_path / "salary_by_years_experience.png"
    assert out_file.exists()

    df_with_nan = df.copy()
    df_with_nan.loc[0, "salary_min_usd"] = float("nan")
    boundary_file = plot_salary_by_years_experience(df_with_nan, tmp_path)
    assert boundary_file.exists()


def test_plot_salary_by_years_experience_invalid(tmp_path: Path) -> None:
    bad_df = _sample_salary_df().drop(columns=["min_experience_years"])
    with pytest.raises(ValueError, match="missing required columns"):
        plot_salary_by_years_experience(bad_df, tmp_path)


def test_plot_overall_salary_distribution_normal_boundary_and_invalid(tmp_path: Path) -> None:
    df = _sample_salary_df()
    out_file = plot_overall_salary_distribution(df, tmp_path)
    assert out_file == tmp_path / "overall_salary_distribution.png"
    assert out_file.exists()

    # Single-value column edge case (KDE can warn or skip on zero variance in some seaborn versions)
    flat_df = pd.DataFrame(
        {
            "salary_min_usd": [70000.0, 70000.0, 70000.0, 70000.0],
            "salary_max_usd": [90000.0, 90000.0, 90000.0, 90000.0],
        }
    )
    flat_out = plot_overall_salary_distribution(flat_df, tmp_path)
    assert flat_out.exists()

    missing_df = _sample_salary_df().drop(columns=["salary_min_usd"])
    with pytest.raises(ValueError, match="missing required columns"):
        plot_overall_salary_distribution(missing_df, tmp_path)


def test_generate_eda_charts_returns_all_three(tmp_path: Path) -> None:
    paths = generate_eda_charts(_sample_salary_df(), tmp_path)
    assert len(paths) == 3
    assert all(p.exists() and p.suffix == ".png" for p in paths)
