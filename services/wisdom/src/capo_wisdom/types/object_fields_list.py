"""Generated from Smithy shape ``com.amazonaws.wisdom#ObjectFieldsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wisdom.types.non_empty_string

ObjectFieldsList: TypeAlias = list["capo_wisdom.types.non_empty_string.NonEmptyString"]


# --- restJson1 ser/de ---
def _serialize_json(value: ObjectFieldsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ObjectFieldsList:
    return [item for item in data if item is not None]
