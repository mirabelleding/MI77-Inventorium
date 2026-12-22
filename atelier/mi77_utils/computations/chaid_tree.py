"""
Chi-squared Automatic Interaction Detection (CHAID).

CHAID is a supervised, non-parametric decision tree algorithm
that recursively partitions the feature space through statistical
significance testing of associations between predictors and the
target variable.

In the supplied configuration, feature-level scores are evaluated
as univariate piecewise-constant functions over ordered decision
boundaries and aggregated through summation. Segment assignment
follows first-match evaluation of compound Boolean predicates.

The resulting representation permits vectorized inference without
explicit reconstruction of the original decision tree.
"""
import operator
import re
from typing import NamedTuple

import numpy as np
import polars as pl


# ----- Scoring -----
class Scorecard(NamedTuple):
    feature: str
    thresholds: np.ndarray
    bins: np.ndarray
    scores: np.ndarray
    missing_bin: int | None
    missing_score: int | None


def _build_scorecard(row: dict) -> Scorecard:
    """
    The CHAID-derived scorecard encodes contiguous numerical
    partitions through descending inclusive lower bounds (>=)
    and a terminal exclusive upper bound (<).

    Reversing the decision boundaries into ascending order permits
    vectorized binary search for bin and score assignment.
    """
    thresholds = []
    bins = []
    scores = []

    n = 1

    while (symbol := row.get(f"op_{n}")) is not None:
        threshold = row[f"range_{n}"]

        if threshold is None or not np.isfinite(threshold):
            raise ValueError(
                f"Invalid threshold: {threshold}"
            )

        match symbol:
            case ">=":
                if thresholds and threshold >= thresholds[-1]:
                    raise ValueError(
                        "Thresholds must be strictly descending"
                    )

                thresholds.append(threshold)

            case "<":
                if (
                    not thresholds
                    or threshold != thresholds[-1]
                    or row.get(f"op_{n + 1}") is not None
                ):
                    raise ValueError(
                        "Invalid terminal interval"
                    )

            case _:
                raise ValueError(
                    f"Unsupported operator: {symbol}"
                )

        bins.append(row[f"bin_{n}"])
        scores.append(row[f"score_{n}"])

        n += 1

    if len(bins) != len(thresholds) + 1:
        raise ValueError("Missing terminal interval")

    return Scorecard(
        feature=row["variable_name"],
        thresholds=np.array(
            thresholds[::-1],
            dtype=np.float64,
        ),
        bins=np.array(
            bins[::-1],
            dtype=np.int64,
        ),
        scores=np.array(
            scores[::-1],
            dtype=np.int64,
        ),
        missing_bin=row["bin_when_missing"],
        missing_score=row["score_when_missing"],
    )


def compile_scorecards(
    configuration: pl.DataFrame,
) -> tuple[Scorecard, ...]:
    return tuple(
        _build_scorecard(row)
        for row in configuration.iter_rows(named=True)
    )


def _score(
    values: np.ndarray,
    scorecard: Scorecard,
) -> tuple[pl.Series, pl.Series]:
    # Right insertion preserves the interval convention [a, b).
    indices = np.searchsorted(
        scorecard.thresholds,
        values,
        side="right",
    )

    missing = pl.Series(np.isnan(values))

    bins = (
        pl.Series(scorecard.bins[indices])
        .set(
            missing,
            scorecard.missing_bin
        )
    )

    scores = (
        pl.Series(scorecard.scores[indices])
        .set(
            missing,
            scorecard.missing_score,
        )
    )

    return bins, scores


def assign_scores(
    df: pl.DataFrame,
    scorecards: tuple[Scorecard, ...],
) -> pl.DataFrame:
    columns = []

    for card in scorecards:
        bins, scores = _score(
            df[card.feature].to_numpy(),
            card,
        )

        columns.extend([
            bins.alias(f"{card.feature}_bin"),
            scores.alias(f"{card.feature}_score"),
        ])

    return df.with_columns(columns)

# ----- Segmentation -----

OPERATORS = {
    ">=": operator.ge,
    "≥": operator.ge,
    "<=": operator.le,
    "≤": operator.le,
    ">": operator.gt,
    "<": operator.lt,
    "=": operator.eq,
}

NUMBER = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:E[+-]?\d+)?"


def _parse_interval(
    column: pl.Expr,
    lower: float,
    upper: float,
    left: str = "<=",
    right: str = "<=",
) -> pl.Expr:
    if (
        not np.isfinite(lower)
        or not np.isfinite(upper)
        or lower > upper
        or (
            lower == upper
            and "<" in (left, right)
        )
    ):
        raise ValueError(
            f"Invalid interval: {lower} {left} x {right} {upper}"
        )

    return (
        OPERATORS[left](lower, column)
        & OPERATORS[right](column, upper)
    )


def _parse_condition(
    feature: str,
    condition: str,
) -> pl.Expr:
    column = pl.col(feature)
    condition = condition.strip().upper()

    if condition == "=NULL":
        return column.is_null()

    between = re.fullmatch(
        rf"BETWEEN\(\s*({NUMBER})\s*,\s*({NUMBER})\s*\)",
        condition,
    )

    if between:
        lower, upper = map(float, between.groups())

        return _parse_interval(column, lower, upper)

    interval = re.fullmatch(
        rf"({NUMBER})\s*(<=|≤|<)\s*"
        rf"[A-Z_]\w*\s*"
        rf"(<=|≤|<)\s*({NUMBER})",
        condition,
    )

    if interval:
        lower, left, right, upper = interval.groups()

        return _parse_interval(
            column,
            float(lower), float(upper),
            left, right,
        )

    comparison = re.fullmatch(
        rf"(>=|<=|≥|≤|>|<|=)?\s*({NUMBER})",
        condition,
    )

    if comparison is None:
        raise ValueError(
            f"Invalid condition: {condition}"
        )

    symbol, operand = comparison.groups()

    # A standalone operand implies equality.
    compare = OPERATORS[symbol or "="]

    return compare(column, float(operand))


def _build_condition(
    row: dict,
    features: tuple[str, ...],
) -> pl.Expr:
    # Empty conditions are implicitly True.
    predicates = [
        _parse_condition(feature, str(row[feature]))
        for feature in features
        if row[feature] is not None
        and str(row[feature]).strip()
    ]

    return (
        pl.all_horizontal(predicates)
        if predicates
        else pl.lit(True)
    )


def compile_segments(
    configuration: pl.DataFrame,
    features: set[str],
) -> pl.Expr:
    """
    Compile compound predicates in configuration order.

    Predicates within each row form a conjunction. Multiple rows
    may satisfy the same observation, with assignment determined
    by the first matching row.
    """
    features = tuple(
        column
        for column in configuration.columns
        if column in features
    )

    expression = None

    for row in configuration.iter_rows(named=True):
        condition = _build_condition(row, features)
        segment = int(row["output"])

        expression = (
            pl.when(condition).then(segment)
            if expression is None
            else (
                expression
                .when(condition)
                .then(segment)
            )
        )

    if expression is None:
        raise ValueError("Empty segmentation configuration")

    return expression.otherwise(None)


def chaid_tree(
    data: pl.DataFrame,
    score_config: pl.DataFrame,
    segment_config: pl.DataFrame,
    *,
    score_name: str = "sum_score",
    segment_name: str = "segment",
) -> pl.DataFrame:
    """
    Evaluate CHAID-derived scorecards and assign segments.

    Parameters
    ----------
    data : pl.DataFrame
        Observations containing the features required for scoring
        and segmentation.
    score_config : pl.DataFrame
        Feature-level configuration specifying decision thresholds,
        bin identifiers, corresponding scores and missing-value
        assignments.
    segment_config : pl.DataFrame
        Ordered compound predicates and their corresponding
        segment identifiers.
    score_name : str, default="sum_score"
        Column name for the aggregate score.
    segment_name : str, default="segment"
        Column name for the assigned segment.

    Returns
    -------
    pl.DataFrame
        Input observations augmented with feature-level bins and
        scores, aggregate scores and segment assignments.

    Notes
    -----
    Feature-level scores are aggregated through summation. A null
    contribution results in a null aggregate score.

    Segment assignment follows first-match precedence. Observations
    satisfying no segmentation rule receive a null segment.
    """
    scorecards = compile_scorecards(score_config)

    segmentation = compile_segments(
        segment_config,
        features=set(data.columns) | {score_name},
    )

    score_columns = [
        pl.col(f"{card.feature}_score")
        for card in scorecards
    ]

    return (
        data
        .pipe(assign_scores, scorecards)
        .with_columns(
            pl.sum_horizontal(
                score_columns,
                ignore_nulls=False,
            ).alias(score_name)
        )
        .with_columns(
            segmentation.alias(segment_name)
        )
    )