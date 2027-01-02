"""Generated from Smithy shape ``com.amazonaws.glacier#NotificationEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glacier.types.string

NotificationEventList: TypeAlias = list["capo_glacier.types.string.string"]


# --- restJson1 ser/de ---
def _serialize_json(value: NotificationEventList) -> list:
    return list(value)


def _deserialize_json(data: list) -> NotificationEventList:
    return [item for item in data if item is not None]
