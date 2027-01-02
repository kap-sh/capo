"""Generated from Smithy shape ``com.amazonaws.connect#MetricThresholdComparison``."""

from typing import Literal, TypeAlias, cast

"""<p>The comparison operator of a metric threshold. Valid values: <code>LESSER</code> | <code>LESSER_OR_EQUAL</code> | <code>GREATER</code>.</p>"""
MetricThresholdComparison: TypeAlias = Literal[
    "LESSER",
    "LESSER_OR_EQUAL",
    "GREATER",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MetricThresholdComparison) -> str:
    return value


def _deserialize_json(data: str) -> MetricThresholdComparison:
    return cast(MetricThresholdComparison, data)
