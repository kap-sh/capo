"""Generated from Smithy shape ``com.amazonaws.iot#RelatedResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.related_resource

RelatedResources: TypeAlias = list["capo_iot.types.related_resource.RelatedResource"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RelatedResources:
    import capo_iot.types.related_resource

    out: RelatedResources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.related_resource._deserialize_json(item))
    return out
