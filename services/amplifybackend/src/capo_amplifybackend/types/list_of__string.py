"""Generated from Smithy shape ``com.amazonaws.amplifybackend#ListOf__string``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string

ListOf__string: TypeAlias = list["capo_amplifybackend.types.__string.__string"]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOf__string) -> list:
    return list(value)


def _deserialize_json(data: list) -> ListOf__string:
    return [item for item in data if item is not None]
