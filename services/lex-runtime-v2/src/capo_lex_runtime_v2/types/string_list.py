"""Generated from Smithy shape ``com.amazonaws.lexruntimev2#StringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_runtime_v2.types.non_empty_string

StringList: TypeAlias = list[
    "capo_lex_runtime_v2.types.non_empty_string.NonEmptyString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StringList) -> list:
    return list(value)


def _deserialize_json(data: list) -> StringList:
    return [item for item in data if item is not None]
