"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#AttributeGroupDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.attribute_group_details

AttributeGroupDetailsList: TypeAlias = list[
    "capo_service_catalog_appregistry.types.attribute_group_details.AttributeGroupDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AttributeGroupDetailsList:
    import capo_service_catalog_appregistry.types.attribute_group_details

    out: AttributeGroupDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog_appregistry.types.attribute_group_details._deserialize_json(
                item
            )
        )
    return out
