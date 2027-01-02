"""Generated from Smithy shape ``com.amazonaws.opensearch#FilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.filter

FilterList: TypeAlias = list["capo_opensearch.types.filter.Filter"]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterList) -> list:
    import capo_opensearch.types.filter

    out: list = []
    for item in value:
        out.append(capo_opensearch.types.filter._serialize_json(item))
    return out
