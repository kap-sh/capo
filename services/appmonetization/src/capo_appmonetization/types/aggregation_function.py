"""Generated from Smithy shape ``com.amazonaws.appmonetization#AggregationFunction``."""

from typing import Literal, TypeAlias, cast

"""Aggregation function applied when computing a metric."""
AggregationFunction: TypeAlias = Literal[
    "SUM",
    "COUNT",
    "MAX",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AggregationFunction) -> str:
    return value


def _deserialize_json(data: str) -> AggregationFunction:
    return cast(AggregationFunction, data)
