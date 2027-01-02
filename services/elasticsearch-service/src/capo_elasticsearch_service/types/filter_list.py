"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#FilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.filter

FilterList: TypeAlias = list["capo_elasticsearch_service.types.filter.Filter"]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterList) -> list:
    import capo_elasticsearch_service.types.filter

    out: list = []
    for item in value:
        out.append(capo_elasticsearch_service.types.filter._serialize_json(item))
    return out
