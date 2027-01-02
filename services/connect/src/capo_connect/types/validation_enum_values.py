"""Generated from Smithy shape ``com.amazonaws.connect#ValidationEnumValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.string

ValidationEnumValues: TypeAlias = list["capo_connect.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: ValidationEnumValues) -> list:
    return list(value)


def _deserialize_json(data: list) -> ValidationEnumValues:
    return [item for item in data if item is not None]
