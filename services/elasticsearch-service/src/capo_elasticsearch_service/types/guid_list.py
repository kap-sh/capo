"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#GUIDList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.guid

GUIDList: TypeAlias = list["capo_elasticsearch_service.types.guid.GUID"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GUIDList:
    return [item for item in data if item is not None]
