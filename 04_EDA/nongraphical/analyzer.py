"""Coordinate loading, table calculation, console reporting, and saving."""

from pathlib import Path

import pandas as pd

from .tables import (
    CATEGORY_COLUMNS, INDEXED_TABLES, MIDPOINT_COLUMN, build_tables, level_counts,
    pair_correlation, prepare_data,
)


class NonGraphicalAnalyzer:
    """Describe the cleaned dataset; underscore names mark internal details by convention."""

    def __init__(self, input_path: Path, output_dir: Path) -> None:
        """Store paths without reading data or creating the output directory."""
        self._input_path = Path(input_path)
        self._output_dir = Path(output_dir)

    def run(self) -> dict[str, pd.DataFrame]:
        """Load the cleaned data, print the analysis, save the tables, and return them."""
        df = self.load_data()
        prepared = prepare_data(df)
        tables = build_tables(prepared)
        self._print_source(df)
        self._print_report(prepared, tables)
        self.save_tables(tables)
        self._print_saved()
        return tables

    def load_data(self) -> pd.DataFrame:
        """Read the cleaned CSV, giving file and parsing failures clear context."""
        if not self._input_path.is_file():
            raise FileNotFoundError(f"Cleaned dataset not found: {self._input_path}")
        try:
            return pd.read_csv(self._input_path)
        except (pd.errors.EmptyDataError, pd.errors.ParserError, UnicodeError) as error:
            raise ValueError(
                f"Cannot parse cleaned dataset {self._input_path}: {error}"
            ) from error
        except OSError as error:
            raise OSError(
                f"Cannot read cleaned dataset {self._input_path}: {error}"
            ) from error

    def save_tables(self, tables: dict[str, pd.DataFrame]) -> None:
        """Write each table to '<name>.csv' in the output directory."""
        try:
            self._output_dir.mkdir(parents=True, exist_ok=True)
            for name, table in tables.items():
                table.to_csv(
                    self._output_dir / f"{name}.csv", index=name in INDEXED_TABLES
                )
        except OSError as error:
            raise OSError(
                f"Cannot save analysis tables to {self._output_dir}: {error}"
            ) from error

    def _print_report(self, df: pd.DataFrame, tables: dict[str, pd.DataFrame]) -> None:
        """Print sections 2-9 in order from the prepared data and its tables."""
        self._print_missing_values(tables)
        self._print_numeric_summary(df, tables)
        self._print_category_counts(df)
        self._print_salary_by_group(tables)
        self._print_experience_by_remote(tables)
        self._print_remote_share(tables)
        self._print_correlations(df, tables)
        self._print_skills(df, tables)

    def _print_source(self, df: pd.DataFrame) -> None:
        """Section 1: the input file and the size of the data as loaded."""
        self._print_heading("1. Read data")
        print(f"Source: {self._input_path}")
        print(f"Jobs: {len(df):,} | Columns: {len(df.columns)}")

    def _print_missing_values(self, tables: dict[str, pd.DataFrame]) -> None:
        """Section 2: missing values per column."""
        self._print_heading("2. Missing values")
        print(tables["missing_values"].to_string(index=False))

    def _print_numeric_summary(
        self, df: pd.DataFrame, tables: dict[str, pd.DataFrame]
    ) -> None:
        """Section 3: numeric summaries and how many jobs have a salary midpoint."""
        self._print_heading("3. Numeric summaries")
        print(tables["numeric_summary"].round(2).to_string(index=False))
        print(
            "Salary midpoint uses only jobs with both bounds. "
            f"Jobs with a midpoint: {df[MIDPOINT_COLUMN].notna().sum():,} of {len(df):,}."
        )

    def _print_category_counts(self, df: pd.DataFrame) -> None:
        """Section 4: job counts and shares for each categorical column."""
        self._print_heading("4. Category counts")
        # Counted per column so each label keeps its own type when printed;
        # the stacked table mixes text and year labels in one column.
        for column in CATEGORY_COLUMNS:
            print(f"\n{column}")
            print(level_counts(df, column).to_string(index=False))

    def _print_salary_by_group(self, tables: dict[str, pd.DataFrame]) -> None:
        """Section 5: salary and experience summaries, one block per grouping column."""
        self._print_heading("5. Salary and experience by group")
        grouped_salary = tables["salary_by_group"]
        for column in grouped_salary["group"].unique():
            print(f"\n{column}")
            view = grouped_salary.loc[grouped_salary["group"] == column]
            print(view.drop(columns="group").round(2).to_string(index=False))

    def _print_experience_by_remote(self, tables: dict[str, pd.DataFrame]) -> None:
        """Section 6: job counts and median salary by experience and work arrangement."""
        self._print_heading("6. Experience level by remote type")
        print("Job counts")
        print(tables["experience_by_remote_counts"].to_string())
        print("\nMedian salary midpoint (USD)")
        print(tables["experience_by_remote_median_salary"].round(2).to_string())

    def _print_remote_share(self, tables: dict[str, pd.DataFrame]) -> None:
        """Section 7: work-arrangement shares within each country."""
        self._print_heading("7. Remote share by country")
        print(tables["remote_share_by_country"].to_string())

    def _print_correlations(
        self, df: pd.DataFrame, tables: dict[str, pd.DataFrame]
    ) -> None:
        """Section 8: the correlation matrix and two pairs with their job counts."""
        self._print_heading("8. Numeric correlations")
        print(tables["numeric_correlation"].to_string())
        jobs, coefficient = pair_correlation(df, "min_experience_years", MIDPOINT_COLUMN)
        print(
            "\nJobs used for experience-to-salary correlation: "
            f"{jobs:,}. Coefficient: {coefficient:.3f}."
        )
        jobs, coefficient = pair_correlation(df, MIDPOINT_COLUMN, "country_avg_salary_usd")
        print(
            "Jobs used for job-midpoint to country-average correlation: "
            f"{jobs:,}. Coefficient: {coefficient:.3f}."
        )
        print(
            "country_avg_salary_usd and country_remote_percentage describe the "
            "country-year, not the individual job."
        )

    def _print_skills(self, df: pd.DataFrame, tables: dict[str, pd.DataFrame]) -> None:
        """Section 9: skill frequencies among jobs with matched skills."""
        self._print_heading("9. Matched skills")
        print(f"Jobs with matched skills: {int(df['has_matched_skills'].sum()):,} of {len(df):,}.")
        print(
            "Most jobs have no skill match. Frequencies below describe matched jobs only "
            "and do not mean unmatched jobs require no skills."
        )
        print(tables["skill_counts"].to_string(index=False))

    def _print_saved(self) -> None:
        """Section 10: where the summary tables were written."""
        self._print_heading("10. Saved tables")
        print(f"Summary tables written to: {self._output_dir}")

    @staticmethod
    def _print_heading(title: str) -> None:
        """Print a numbered-looking heading so console output stays scannable."""
        print(f"\n{'=' * 72}\n{title}\n{'=' * 72}")
