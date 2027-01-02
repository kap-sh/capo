"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsBooleanConditionComparison``."""

from typing import Literal, TypeAlias, cast

"""<p>The comparison operator of a boolean condition. Valid values: <code>IS_TRUE</code> | <code>IS_FALSE</code>.</p>"""
AnalyticsBooleanConditionComparison: TypeAlias = Literal[
    "IS_TRUE",
    "IS_FALSE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsBooleanConditionComparison) -> str:
    return value


def _deserialize_json(data: str) -> AnalyticsBooleanConditionComparison:
    return cast(AnalyticsBooleanConditionComparison, data)
