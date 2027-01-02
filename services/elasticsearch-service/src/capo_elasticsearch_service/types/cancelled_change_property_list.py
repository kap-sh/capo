"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#CancelledChangePropertyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.cancelled_change_property

CancelledChangePropertyList: TypeAlias = list[
    "capo_elasticsearch_service.types.cancelled_change_property.CancelledChangeProperty"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CancelledChangePropertyList:
    import capo_elasticsearch_service.types.cancelled_change_property

    out: CancelledChangePropertyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.cancelled_change_property._deserialize_json(
                item
            )
        )
    return out
