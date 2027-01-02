"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#ApplicationTagDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.tag_key
    import capo_service_catalog_appregistry.types.tag_value

ApplicationTagDefinition: TypeAlias = dict[
    "capo_service_catalog_appregistry.types.tag_key.TagKey",
    "capo_service_catalog_appregistry.types.tag_value.TagValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApplicationTagDefinition:
    out: ApplicationTagDefinition = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
