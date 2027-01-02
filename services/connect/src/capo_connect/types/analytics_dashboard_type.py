"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDashboardType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of an analytics dashboard. Valid values: <code>CUSTOMER_MANAGED</code> | <code>AWS_MANAGED</code>.</p>"""
AnalyticsDashboardType: TypeAlias = Literal[
    "CUSTOMER_MANAGED",
    "AWS_MANAGED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsDashboardType) -> str:
    return value


def _deserialize_json(data: str) -> AnalyticsDashboardType:
    return cast(AnalyticsDashboardType, data)
