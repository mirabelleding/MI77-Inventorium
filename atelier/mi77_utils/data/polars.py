from __future__ import annotations

from typing import TYPE_CHECKING, Literal

if TYPE_CHECKING:
    import polars as pl


def estimate_column_memories(
    df: pl.DataFrame,
    unit: Literal["b", "kb", "mb", "gb", "tb"] = "b",
) -> dict[str, int | float]:
    """
    Returns estimated memory sizes of individual Polars DataFrame columns.

    Parameters
    ----------
    df : polars.DataFrame
        DataFrame containing the columns to measure.
    unit : {"b", "kb", "mb", "gb", "tb"}, default "b"
        Unit of memory measurement.

    Returns
    -------
    dict of str to int or float
        Column names mapped to their estimated memory sizes.
    """
    return {
        col.name: col.estimated_size(unit)
        for col in df.get_columns()
    }