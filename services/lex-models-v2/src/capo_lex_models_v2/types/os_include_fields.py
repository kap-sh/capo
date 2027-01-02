"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#OSIncludeFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.include_field

OSIncludeFields: TypeAlias = list["capo_lex_models_v2.types.include_field.IncludeField"]


# --- restJson1 ser/de ---
def _serialize_json(value: OSIncludeFields) -> list:
    return list(value)


def _deserialize_json(data: list) -> OSIncludeFields:
    return [item for item in data if item is not None]
