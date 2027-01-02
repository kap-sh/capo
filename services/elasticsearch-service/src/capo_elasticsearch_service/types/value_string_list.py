"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ValueStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.non_empty_string

ValueStringList: TypeAlias = list[
    "capo_elasticsearch_service.types.non_empty_string.NonEmptyString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ValueStringList) -> list:
    return list(value)
