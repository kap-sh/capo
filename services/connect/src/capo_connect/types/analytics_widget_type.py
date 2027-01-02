"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of an analytics widget. Valid values: <code>CUSTOMER_MANAGED</code> | <code>AWS_MANAGED</code>.</p>"""
AnalyticsWidgetType: TypeAlias = Literal[
    "CUSTOMER_MANAGED",
    "AWS_MANAGED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsWidgetType) -> str:
    return value


def _deserialize_json(data: str) -> AnalyticsWidgetType:
    return cast(AnalyticsWidgetType, data)
