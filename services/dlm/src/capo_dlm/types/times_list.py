"""Generated from Smithy shape ``com.amazonaws.dlm#TimesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dlm.types.time

TimesList: TypeAlias = list["capo_dlm.types.time.Time"]


# --- restJson1 ser/de ---
def _serialize_json(value: TimesList) -> list:
    return list(value)


def _deserialize_json(data: list) -> TimesList:
    return [item for item in data if item is not None]
