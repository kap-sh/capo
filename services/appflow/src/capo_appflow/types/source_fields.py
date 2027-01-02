"""Generated from Smithy shape ``com.amazonaws.appflow#SourceFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.string

SourceFields: TypeAlias = list["capo_appflow.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: SourceFields) -> list:
    return list(value)


def _deserialize_json(data: list) -> SourceFields:
    return [item for item in data if item is not None]
