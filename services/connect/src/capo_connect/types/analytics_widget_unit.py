"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetUnit``."""

from typing import Literal, TypeAlias, cast

"""<p>The unit of a value in a widget. Valid values: <code>SECONDS</code> | <code>MINUTES</code> | <code>HOURS</code> | <code>DAYS</code>.</p>"""
AnalyticsWidgetUnit: TypeAlias = Literal[
    "SECONDS",
    "MINUTES",
    "HOURS",
    "DAYS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsWidgetUnit) -> str:
    return value


def _deserialize_json(data: str) -> AnalyticsWidgetUnit:
    return cast(AnalyticsWidgetUnit, data)
