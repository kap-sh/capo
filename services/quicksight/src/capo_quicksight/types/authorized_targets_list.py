"""Generated from Smithy shape ``com.amazonaws.quicksight#AuthorizedTargetsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.string

AuthorizedTargetsList: TypeAlias = list["capo_quicksight.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: AuthorizedTargetsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AuthorizedTargetsList:
    return [item for item in data if item is not None]
