"""Generated from Smithy shape ``com.amazonaws.clouddirectory#FacetAttributeUpdateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.facet_attribute_update

FacetAttributeUpdateList: TypeAlias = list[
    "capo_clouddirectory.types.facet_attribute_update.FacetAttributeUpdate"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FacetAttributeUpdateList) -> list:
    import capo_clouddirectory.types.facet_attribute_update

    out: list = []
    for item in value:
        out.append(
            capo_clouddirectory.types.facet_attribute_update._serialize_json(item)
        )
    return out
