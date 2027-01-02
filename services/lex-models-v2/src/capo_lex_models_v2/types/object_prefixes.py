"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ObjectPrefixes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.object_prefix

ObjectPrefixes: TypeAlias = list["capo_lex_models_v2.types.object_prefix.ObjectPrefix"]


# --- restJson1 ser/de ---
def _serialize_json(value: ObjectPrefixes) -> list:
    return list(value)


def _deserialize_json(data: list) -> ObjectPrefixes:
    return [item for item in data if item is not None]
