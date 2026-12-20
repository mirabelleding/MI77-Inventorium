from datetime import date, datetime
from pathlib import Path

import pandas as pd
import polars as pl


def df_to_sql(
    df: pd.DataFrame | pl.DataFrame,
    target_table: str,
    file_name: str,
    batch_size: int = 1000,
) -> None:
    """
    Generates a SQL script containing batched INSERT statements
    from a pandas or Polars DataFrame.

    Parameters
    ----------
    df : pandas.DataFrame or polars.DataFrame
        DataFrame containing the records to insert.
    target_table : str
        Target table name, optionally including the schema.
    file_name : str
        Output file name or path, excluding the .sql extension.
    batch_size : int, default 1000
        Maximum number of records per INSERT statement.

    Returns
    -------
    None

    Notes
    -----
    Column names are taken directly from the input DataFrame.
    Missing values are represented as SQL NULL, and single quotes
    within string values are escaped.

    Date and datetime values are formatted as YYYY-MM-DD,
    excluding time components.

    The default batch size follows SQL Server's 1,000-row limit
    for INSERT ... VALUES statements. Batches are separated
    using the GO command.

    Table and column identifiers are used as supplied and are
    not automatically quoted or validated.
    """
    def sql_value(v):
        if pd.isna(v):
            return "NULL"

        if isinstance(v, (pd.Timestamp, datetime, date)):
            return f"'{v:%Y-%m-%d}'"

        if isinstance(v, str):
            return "'" + v.replace("'", "''") + "'"

        return str(v)

    cols = list(df.columns)
    column_names = ",\n    ".join(cols)

    insert_header = (
        f"INSERT INTO {target_table} (\n"
        f"    {column_names}\n"
        f")\nVALUES\n"
    )

    sql_parts = []

    for start in range(0, len(df), batch_size):
        if isinstance(df, pd.DataFrame):
            rows = df.iloc[start:start + batch_size].itertuples(
                index=False, name=None
            )
        else:
            rows = df.slice(start, batch_size).iter_rows()

        values = [
            f"({', '.join(sql_value(v) for v in row)})"
            for row in rows
        ]

        sql_parts.append(
            insert_header
            + ",\n".join(values)
            + "\nGO\n"
        )

    Path(f"{file_name}.sql").write_text(
        "\n\n".join(sql_parts),
        encoding="utf-8",
    )