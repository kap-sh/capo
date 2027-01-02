"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetSortDirection``."""

from typing import Literal, TypeAlias, cast

"""<p>The sort direction of widget data. Valid values: <code>ASC</code> | <code>DESC</code>.</p>"""
AnalyticsWidgetSortDirection: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsWidgetSortDirection) -> str:
    return value


def _deserialize_json(data: str) -> AnalyticsWidgetSortDirection:
    return cast(AnalyticsWidgetSortDirection, data)
