"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetDoubleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.double

AnalyticsWidgetDoubleList: TypeAlias = list["capo_connect.types.double.Double"]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsWidgetDoubleList) -> list:
    return [
        (
            "NaN"
            if item != item
            else "Infinity"
            if item == float("inf")
            else "-Infinity"
            if item == float("-inf")
            else item
        )
        for item in value
    ]


def _deserialize_json(data: list) -> AnalyticsWidgetDoubleList:
    return [float(item) for item in data if item is not None]
