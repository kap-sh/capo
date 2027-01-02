"""Generated from Smithy shape ``com.amazonaws.serverlessapplicationrepository#__listOf__string``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_serverlessapplicationrepository.types.__string

__listOf__string: TypeAlias = list[
    "capo_serverlessapplicationrepository.types.__string.__string"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOf__string) -> list:
    return list(value)


def _deserialize_json(data: list) -> __listOf__string:
    return [item for item in data if item is not None]
