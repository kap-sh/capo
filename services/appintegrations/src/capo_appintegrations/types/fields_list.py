"""Generated from Smithy shape ``com.amazonaws.appintegrations#FieldsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appintegrations.types.fields

FieldsList: TypeAlias = list["capo_appintegrations.types.fields.Fields"]


# --- restJson1 ser/de ---
def _serialize_json(value: FieldsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> FieldsList:
    return [item for item in data if item is not None]
