"""Generated from Smithy shape ``com.amazonaws.clouddirectory#FacetAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.facet_attribute

FacetAttributeList: TypeAlias = list[
    "capo_clouddirectory.types.facet_attribute.FacetAttribute"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FacetAttributeList) -> list:
    import capo_clouddirectory.types.facet_attribute

    out: list = []
    for item in value:
        out.append(capo_clouddirectory.types.facet_attribute._serialize_json(item))
    return out


def _deserialize_json(data: list) -> FacetAttributeList:
    import capo_clouddirectory.types.facet_attribute

    out: FacetAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_clouddirectory.types.facet_attribute._deserialize_json(item))
    return out
