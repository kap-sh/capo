"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsStringConditionComparison``."""

from typing import Literal, TypeAlias, cast

"""<p>The comparison operator of a string condition. Valid values: <code>MATCHES_ANY</code> | <code>NOT_EXISTS</code>.</p>"""
AnalyticsStringConditionComparison: TypeAlias = Literal[
    "MATCHES_ANY",
    "NOT_EXISTS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsStringConditionComparison) -> str:
    return value


def _deserialize_json(data: str) -> AnalyticsStringConditionComparison:
    return cast(AnalyticsStringConditionComparison, data)
