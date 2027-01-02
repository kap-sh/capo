"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDashboardStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of an analytics dashboard. Valid values: <code>PUBLISHED</code> | <code>SAVED</code>.</p>"""
AnalyticsDashboardStatus: TypeAlias = Literal[
    "PUBLISHED",
    "SAVED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsDashboardStatus) -> str:
    return value


def _deserialize_json(data: str) -> AnalyticsDashboardStatus:
    return cast(AnalyticsDashboardStatus, data)
