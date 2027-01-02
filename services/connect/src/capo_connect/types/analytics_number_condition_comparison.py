"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsNumberConditionComparison``."""

from typing import Literal, TypeAlias, cast

"""<p>The comparison operator of a number condition. Valid values: <code>LESSER</code> | <code>LESSER_OR_EQUAL</code> | <code>GREATER</code> | <code>GREATER_OR_EQUAL</code> | <code>BETWEEN</code> | <code>EQUAL</code>.</p>"""
AnalyticsNumberConditionComparison: TypeAlias = Literal[
    "LESSER",
    "LESSER_OR_EQUAL",
    "GREATER",
    "GREATER_OR_EQUAL",
    "BETWEEN",
    "EQUAL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsNumberConditionComparison) -> str:
    return value


def _deserialize_json(data: str) -> AnalyticsNumberConditionComparison:
    return cast(AnalyticsNumberConditionComparison, data)
