"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#Resources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.resource_info

Resources: TypeAlias = list[
    "capo_service_catalog_appregistry.types.resource_info.ResourceInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Resources:
    import capo_service_catalog_appregistry.types.resource_info

    out: Resources = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog_appregistry.types.resource_info._deserialize_json(item)
        )
    return out
