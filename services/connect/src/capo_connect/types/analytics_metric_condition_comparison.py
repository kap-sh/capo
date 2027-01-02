"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsMetricConditionComparison``."""

from typing import Literal, TypeAlias, cast

"""<p>The comparison operator of a metric condition. Valid values: <code>LESSER</code> | <code>LESSER_OR_EQUAL</code> | <code>GREATER</code> | <code>GREATER_OR_EQUAL</code> | <code>EQUAL</code> | <code>NOT_APPLICABLE</code>.</p>"""
AnalyticsMetricConditionComparison: TypeAlias = Literal[
    "LESSER",
    "LESSER_OR_EQUAL",
    "GREATER",
    "GREATER_OR_EQUAL",
    "EQUAL",
    "NOT_APPLICABLE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsMetricConditionComparison) -> str:
    return value


def _deserialize_json(data: str) -> AnalyticsMetricConditionComparison:
    return cast(AnalyticsMetricConditionComparison, data)
