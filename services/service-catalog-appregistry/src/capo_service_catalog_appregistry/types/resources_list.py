"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#ResourcesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.resources_list_item

ResourcesList: TypeAlias = list[
    "capo_service_catalog_appregistry.types.resources_list_item.ResourcesListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourcesList:
    import capo_service_catalog_appregistry.types.resources_list_item

    out: ResourcesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog_appregistry.types.resources_list_item._deserialize_json(
                item
            )
        )
    return out
