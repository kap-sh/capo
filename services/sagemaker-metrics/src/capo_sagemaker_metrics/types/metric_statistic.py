"""Generated from Smithy shape ``com.amazonaws.sagemakermetrics#MetricStatistic``."""

from typing import Literal, TypeAlias

MetricStatistic: TypeAlias = Literal[
    "Min",
    "Max",
    "Avg",
    "Count",
    "StdDev",
    "Last",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MetricStatistic) -> str:
    return value
