"""Generated from Smithy shape ``com.amazonaws.deadline#OutputRelativeDirectoriesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.string

OutputRelativeDirectoriesList: TypeAlias = list["capo_deadline.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: OutputRelativeDirectoriesList) -> list:
    return list(value)


def _deserialize_json(data: list) -> OutputRelativeDirectoriesList:
    return [item for item in data if item is not None]
