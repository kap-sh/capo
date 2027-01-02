"""Generated from Smithy shape ``com.amazonaws.connect#MonthList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.month

MonthList: TypeAlias = list["capo_connect.types.month.Month"]


# --- restJson1 ser/de ---
def _serialize_json(value: MonthList) -> list:
    return list(value)


def _deserialize_json(data: list) -> MonthList:
    return [item for item in data if item is not None]
