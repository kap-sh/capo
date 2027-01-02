"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.string

AnalyticsWidgetStringList: TypeAlias = list["capo_connect.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsWidgetStringList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AnalyticsWidgetStringList:
    return [item for item in data if item is not None]
