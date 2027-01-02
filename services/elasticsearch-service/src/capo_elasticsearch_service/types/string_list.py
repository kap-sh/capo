"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#StringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.string

StringList: TypeAlias = list["capo_elasticsearch_service.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: StringList) -> list:
    return list(value)


def _deserialize_json(data: list) -> StringList:
    return [item for item in data if item is not None]
