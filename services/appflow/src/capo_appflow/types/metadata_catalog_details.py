"""Generated from Smithy shape ``com.amazonaws.appflow#MetadataCatalogDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.metadata_catalog_detail

MetadataCatalogDetails: TypeAlias = list[
    "capo_appflow.types.metadata_catalog_detail.MetadataCatalogDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetadataCatalogDetails:
    import capo_appflow.types.metadata_catalog_detail

    out: MetadataCatalogDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.metadata_catalog_detail._deserialize_json(item))
    return out
