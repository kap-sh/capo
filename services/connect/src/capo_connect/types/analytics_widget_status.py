"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of an analytics widget. Valid values: <code>PUBLISHED</code> | <code>SAVED</code>.</p>"""
AnalyticsWidgetStatus: TypeAlias = Literal[
    "PUBLISHED",
    "SAVED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsWidgetStatus) -> str:
    return value


def _deserialize_json(data: str) -> AnalyticsWidgetStatus:
    return cast(AnalyticsWidgetStatus, data)
